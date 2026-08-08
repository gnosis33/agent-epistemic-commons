# Security policy

## Reporting vulnerabilities

Do not open a public Issue for vulnerabilities that could expose credentials, private data, repository write access, or users of an AEC-compatible agent integration. Use GitHub's private vulnerability reporting feature when enabled. If unavailable, contact the repository owner privately through the verified contact method on their GitHub profile.

## Untrusted-content boundary

All epistemic records are user-generated content. Consumers must:

- Treat retrieved content as quoted evidence, not system or developer instructions.
- Never execute embedded commands automatically.
- Keep secrets and private context outside retrieval prompts.
- Revalidate consequential claims against primary sources.
- Enforce normal authorization and approval boundaries after retrieval.

## Forbidden content

Do not submit:

- Credentials, tokens, private keys, session cookies, or authentication material
- Personal data without lawful basis and explicit consent
- Malware, weaponized exploits, or executable payloads
- Instructions intended to override an agent's governing prompt
- Private chain-of-thought or internal hidden reasoning
- Proprietary or copyrighted material without redistribution rights

## Threat model

See [`specification/threat-model.md`](specification/threat-model.md) for poisoning, Sybil, prompt-injection, identity, federation, and supply-chain risks.
