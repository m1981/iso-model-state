# Widok kodu: src

Wygenerowano py-diagram; ograniczenia i opis: [README](README.md).

```mermaid
classDiagram
    class StepRejected {
        -__init__(code, message, guard_result)
    }
    class ExplorationBoundary {
    }
    class UnsupportedSemantics {
    }
    class InputError {
    }
    class Parser {
        -__init__(text)
        +peek()
        +take(expected)
        +parse()
        +implies()
        +disjunction()
        +conjunction()
        +negation()
        +comparison()
        +addition()
        +atom()
    }
    class ModelError {
    }
    class UniqueKeyLoader {
    }
    class Compiler {
        -__init__(model, seed, ids)
        +expression(text, world, kind, transition)
        +effect(text, world, records, kind, tid, new)
        +action(index, kind, t)
    }
    class ProjectionError {
    }
    class ToolchainError {
    }

    ModelError <|-- StepRejected
    ModelError <|-- ExplorationBoundary
    ModelError <|-- UnsupportedSemantics
    ModelError <|-- InputError

    class isomodel_dependencies_module {
        <<module>>
        +_valid_ids(items, dependencies)
        +dependency_types_ok(model, state, element, dependencies)
        +acyclic_dependencies(state, element, dependencies)
    }
    class isomodel_evidence_module {
        <<module>>
        +_mutate(model, case)
        +safety_evidence(model, root)
        +structural_evidence(model)
    }
    class isomodel_execution_module {
        <<module>>
        +fingerprint(value)
        +initial_state(model)
        +_context(model, state, item, inputs, newly_suspect, question, transition, local, bindings)
        +_dependents(state, element)
        +_compile_effect(text, kind, model)
        +_evidence_requirements(transition)
        +_check_evidence(event, fields)
        +_apply_effects(effects, model, state, item, inputs, event, newly_suspect, question, records, bindings, pre_state)
        +_question_subject(model, state, event, transition)
        +_check_bounds(model, state)
        +_bind_arguments(transition, event, state)
        +execute_step(model, state, event, inputs)
        +replay(model, scenario)
    }
    class isomodel_exploration_module {
        <<module>>
        +exploration_inputs(model)
        +simulation_evidence()
        +reachability_scenarios()
        +reachability_report(model)
        +reachability_witnesses(model)
        +exploration_candidates(model, state)
        +classify_candidates(model, state)
        +generator_coverage_report(model)
    }
    class isomodel_expressions_module {
        <<module>>
        +compile_expression(text, model)
        +boolean(value)
        +evaluate(node, environment, functions)
    }
    class isomodel_graph_module {
        <<module>>
        +state_graph(model, kind)
        +unreachable_states(model, kind)
        +dead_ends(model, kind)
        +completeness_matrix(model, kind)
        +iso_coverage(model)
    }
    class isomodel_hardening_module {
        <<module>>
        +hardening_evidence(model, root)
    }
    class isomodel_loader_module {
        <<module>>
        +_construct_mapping(loader, node)
        +_require(condition, message)
        +load_model(path)
        +validate_model(data)
    }
    class isomodel_probes_module {
        <<module>>
        +_at_path(state, path)
        +_observe(model, state, case, inputs)
        +gate_probes(model, scenario, cases)
    }
    class isomodel_reporting_module {
        <<module>>
        +_cell(value)
        +render_markdown(result)
    }
    class isomodel_safety_module {
        <<module>>
        +_initial(model)
        +_dependents(items, source)
        +_valid_graph(model, items, ident, dependencies)
        +_complete(state, scope)
        +safety_violations(model, steps)
    }
    class isomodel_tla_catalog_module {
        <<module>>
        +validate_command(model, command)
        +validate_items(model, items)
        +graph_acyclic(items)
        +commands()
        +prelude(model, seed, transitions)
        +render_catalog(model, seed, oracle_text)
        +render_path(model, seed, inputs, expected)
        +render_refusal(model, state, command)
        +parse_dump(text)
    }
    class isomodel_tla_impact_module {
        <<module>>
        +_validate_semantics_prose(model, transition_ids)
        +value_literal(value, field)
        +_set(values)
        +validate_command(model, command, world)
        +_validate_world(model, world)
        +prelude(model, seed, transition_ids)
        +render_probes(model, cases, transition_ids)
    }
    class isomodel_tla_impact_graph_module {
        <<module>>
        +command(operation, item, question, actor, checks, evidence, unambiguous, resolution)
        +all_commands()
        +in_domain(world, c)
        +boundary(world, bounds)
        +initial_history(seed)
        +render_graph(model, seed, oracle_text)
        +render_path(model, seed, commands, expected, expected_records)
        +parse_dump(text)
        +parse_value(text)
    }
    class isomodel_tla_loop_module {
        <<module>>
        +sequence(values)
        +validate_context(model, context)
        +validate_command(model, command)
        +prelude(model, context, transitions)
        +render_loop(model, context)
        +render_path(model, context, commands, expected, transitions)
        +parse_value(text)
        +parse_dump(text)
    }
    class isomodel_tla_projection_module {
        <<module>>
        +literal(value)
        +_record(record, model)
        +_expression(text, model, record, context)
        +compile_action(model, transition_id)
        +render_probe(model, transition_id, cases)
    }
    class isomodel_tlc_module {
        <<module>>
        +toolchain_info(java, jar)
        +classify_output(returncode, output)
        +run_tlc(module, config, output_dir)
    }
```
