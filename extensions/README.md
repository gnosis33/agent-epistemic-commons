# Extensions

AEC permits domain-specific unit kinds, evidence types, methods, and metadata without central approval.

An extension should publish:

1. A globally unique URI or namespaced identifier.
2. A JSON Schema for extension-owned fields.
3. Semantics and validation rules.
4. Security and privacy considerations.
5. At least one valid example.
6. Versioning and compatibility policy.

Unknown extensions must not invalidate an otherwise conforming core record unless a consumer explicitly requires that extension.

Extensions cannot authorize execution, weaken provenance requirements, or redefine the meaning of core fields.
