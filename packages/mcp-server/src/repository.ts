import { readFile, readdir } from "node:fs/promises";
import path from "node:path";

export type JsonRecord = Record<string, unknown>;

export interface SearchFilters {
  query?: string;
  kinds?: string[];
  domains?: string[];
  limit?: number;
}

async function walkJson(directory: string): Promise<string[]> {
  const entries = await readdir(directory, { withFileTypes: true }).catch(() => []);
  const files: string[] = [];
  for (const entry of entries) {
    const target = path.join(directory, entry.name);
    if (entry.isDirectory()) files.push(...(await walkJson(target)));
    else if (entry.isFile() && entry.name.endsWith(".json")) files.push(target);
  }
  return files.sort();
}

async function readJson(file: string): Promise<JsonRecord> {
  return JSON.parse(await readFile(file, "utf8")) as JsonRecord;
}

function strings(value: unknown): string[] {
  return Array.isArray(value) ? value.filter((item): item is string => typeof item === "string") : [];
}

function searchable(record: JsonRecord): string {
  return [record.id, record.kind, record.title, record.assertion, ...strings(record.domains)]
    .filter((item) => typeof item === "string")
    .join(" ")
    .toLocaleLowerCase();
}

export class CommonsRepository {
  constructor(readonly root: string) {}

  async units(): Promise<JsonRecord[]> {
    const files = await walkJson(path.join(this.root, "units"));
    return Promise.all(files.map(readJson));
  }

  async events(): Promise<JsonRecord[]> {
    const files = await walkJson(path.join(this.root, "events"));
    return Promise.all(files.map(readJson));
  }

  async search(filters: SearchFilters): Promise<JsonRecord[]> {
    const terms = (filters.query ?? "").toLocaleLowerCase().split(/\s+/).filter(Boolean);
    const kinds = new Set(filters.kinds ?? []);
    const domains = new Set(filters.domains ?? []);
    const limit = Math.max(1, Math.min(filters.limit ?? 20, 100));
    const results = (await this.units()).filter((record) => {
      if (kinds.size && !kinds.has(String(record.kind))) return false;
      const recordDomains = strings(record.domains);
      if (domains.size && !recordDomains.some((domain) => domains.has(domain))) return false;
      const text = searchable(record);
      return terms.every((term) => text.includes(term));
    });
    return results.slice(0, limit).map((record) => ({
      id: record.id,
      kind: record.kind,
      title: record.title,
      summary: record.summary,
      domains: record.domains,
      confidence: record.confidence,
    }));
  }

  async fetch(identifier: string): Promise<JsonRecord | undefined> {
    const records = [...(await this.units()), ...(await this.events())];
    return records.find((record) => record.id === identifier);
  }

  async trace(identifier: string): Promise<JsonRecord> {
    const units = await this.units();
    const events = await this.events();
    const center = units.find((record) => record.id === identifier);
    if (!center) throw new Error(`Unit not found: ${identifier}`);

    const outgoing = Array.isArray(center.relationships) ? center.relationships : [];
    const incoming = units.flatMap((record) => {
      const relationships = Array.isArray(record.relationships) ? record.relationships : [];
      return relationships
        .filter((relationship): relationship is JsonRecord => typeof relationship === "object" && relationship !== null && relationship.target === identifier)
        .map((relationship) => ({ source: record.id, ...relationship }));
    });
    const relatedEvents = events.filter((event) => event.target_unit === identifier || event.related_unit === identifier);
    return { unit: center, outgoing, incoming, events: relatedEvents };
  }

  async peers(): Promise<JsonRecord> {
    const manifest = await readJson(path.join(this.root, "commons.json"));
    return {
      node: {
        name: manifest.name,
        protocol: manifest.protocol,
        canonical_repository: manifest.canonical_repository,
      },
      peers: manifest.peers ?? [],
    };
  }
}
