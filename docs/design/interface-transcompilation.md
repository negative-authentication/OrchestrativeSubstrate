# Design seed: Interface transcompilation with capability virtualization

**Status:** Design seed — preserve, do not prematurely expand into a programme.
**Source:** User design discussion, 2026-12-24/25.

## Core idea

Instead of embedding applications inside a host, extract each application's *effective operational interface* and reconstitute it within a single composed application. Underlying runtimes remain independently addressable; presentation and interaction semantics become composable.

## Virtualized interface primitives

| Primitive | Effective operation |
|---|---|
| Invoke | Execute an application capability |
| Read | Retrieve exposed state |
| Write | Modify authorized state |
| Subscribe | Observe events |
| Render | Materialize an interface component |
| Transfer | Exchange artifacts |
| Inspect | Discover capabilities and constraints |
| Resolve | Map virtual references to native resources |

A primitive may resolve to an official API, Android Intent, browser interaction, IPC call, or custom plugin.

## Interface Intermediate Representation (IIR)

```
interface Capability {
    identity: CapabilityRef;
    inputs: TypeSchema;
    outputs: TypeSchema;
    state: StateContract;
    effects: EffectContract;
    permissions: AuthorityContract;
    presentation: InterfaceFragment;
    bindings: RuntimeBinding[];
    limitations: Limitation[];
}
```

From the IIR you can generate native, web, CLI, TUI, or agent-facing surfaces, and compose capabilities never designed to coexist.

## Relation to MCP

MCP standardizes model-to-capability connectivity (exposed tools/resources/prompts). Interface transcompilation describes how an application's effective capabilities, state, and interaction semantics are represented, transported, and recomposed — MCP could become one compilation target/binding rather than the foundational architecture.

| Dimension | MCP | Interface transcompilation |
|---|---|---|
| Primary concern | Model-to-capability connectivity | Application composition |
| Interface | Exposed tools and resources | Virtualized interaction primitives |
| State | Server-defined access | Explicit state and transition contracts |
| Presentation | Host-dependent | Composable interface representations |
| Consumer | AI hosts | Humans, agents, applications |

## Virtualization vs logical function extraction

Two ways to obtain the same abstract capability:

| | Virtualization | Logical function extraction |
|---|---|---|
| Implementation | Retained | Reconstructed/relocated |
| Execution | Delegated to original runtime | Executed independently |
| Dependencies | Native environment necessary | Explicitly recovered |
| State | Referenced/synchronized | Represented/migrated |
| Offline potential | Runtime-dependent | Potentially independent |

Mixed realization: one application can contain extracted functions, virtualized capabilities, reconstructed interfaces, and native passthrough, with the user unaware of the distinction.

## Capability identity vs realization

`C=(I, S, T, E, A)` — interface, state contract, transition semantics, observable effects, authority constraints. Multiple implementations can realize one contract within an equivalence envelope. Extraction does not automatically preserve behavior (hidden state, server-side logic, external dependencies). Source access and licensing constrain extraction.

## Open problem: semantic fidelity

Not every interface can be faithfully translated; some capabilities require native passthrough. Incompleteness should be explicitly representable rather than forcing universal compatibility. Meaningful differences (session semantics, persistence, permissions, execution guarantees) between two `send_message()` primitives must remain inspectable.

## Connection to OrchestrativeSubstrate roadmap

- HNS-003 Dynamic capability registry: the Capability contract (identity, inputs/outputs, state, effects, permissions, bindings, limitations) is a natural registry entry schema.
- HNS-004 Authenticated connector: `bindings: RuntimeBinding[]` and `permissions: AuthorityContract` map to connector grants and execution budgets.
- HNS-006 Shared relational substrate: `state: StateContract` and `effects: EffectContract` map to relational state and transition records.
- Unresolved: semantic fidelity / equivalence envelope — where native passthrough is required.
