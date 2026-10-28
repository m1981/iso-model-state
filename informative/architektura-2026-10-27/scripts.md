# Widok kodu: scripts

Wygenerowano py-diagram; ograniczenia i opis: [README](README.md).

```mermaid
classDiagram
    class UniqueKeyLoader {
    }


    class check_model_module {
        <<module>>
        +construct_mapping(loader, node)
        +main()
    }
    class render_process_module {
        <<module>>
        +quote(value)
        +node(ident, label, **attributes)
        +edge(source, target, label, **attributes)
        +render(name, title, lines, output)
        +main()
    }
    class run_e2_module {
        <<module>>
        +build_report()
        +render(report)
        +main()
    }
    class run_e3_module {
        <<module>>
        +variants(model, cases)
        +python_observations(model, cases, transition)
        +run_projection(model, cases, transition, directory, args)
        +build(args)
        +render(report)
        +main()
    }
    class run_e3_catalog_module {
        <<module>>
        +load_oracle()
        +canonical(value)
        +key(state)
        +actual_step(model, items, command, transitions, base)
        +python_graph(model, seed, transitions, budget, version)
        +run_module(texts, directory, args)
        +graph_probe(model, seed, directory, args)
        +path_probe(model, seed, inputs, expected, directory, args)
        +expected_path(seed, updates)
        +cmd(op, item, actor, evidence)
        +bad_seeds(seed)
        +mutants(model, seed)
        +source_manifest()
        +build(args)
        +render(r)
        +main()
    }
    class run_e3_impact_module {
        <<module>>
        +load_oracle()
        +canonical(x, field)
        +key(x)
        +executor(model)
        +event_for(c, ids)
        +actual(model, world, c, ids, engine)
        +next_node(before, c, result, reference, bounds)
        +python_graph(model, seed, ids, depth, history)
        +run_module(texts, directory, args)
        +graph_probe(model, seed, directory, args, ids, history, depth)
        +source_manifest()
        +load_cases()
        +observed_probes(model, cases, engine)
        +probes(model, cases, directory, args)
        +patched(texts, seed, special)
        +mutant_engine(model, special)
        +mutation_probe(mutant, directory, args)
        +path_probe(model, w, directory, args)
        +verify_prefix(model, oracle)
        +controls(model, seed)
        +boundary_cases(oracle)
        +boundary_evidence(model, cases)
        +release_prefixes(model, cases, oracle)
        +grouped_probes(model, cases, directory, args)
        +pending_refusals(model, cases)
        +monitor_probe(model, seed, oracle, name, directory, args)
        +build(args)
        +tlc_results(value)
        +exit_code(result)
        +report(result)
        +main()
    }
    class run_e3_loop_module {
        <<module>>
        +load_oracle()
        +commands()
        +state_key(state)
        +oracle_table(context)
        +global_state(model, context, item)
        +actual_step(model, context, before, command, transitions)
        +python_graph(model, context, transitions)
        +run_module(module_config, directory, args)
        +graph_probe(model, context, directory, args, transitions, violation)
        +path_probe(model, context, inputs, expected, directory, args)
        +mutant_cases(model, contexts)
        +history_probes(model, contexts, out, args)
        +source_manifest()
        +verify_sources(before)
        +build(args)
        +render(r)
        +main()
    }
    class run_scenario_module {
        <<module>>
        +main()
    }
```
