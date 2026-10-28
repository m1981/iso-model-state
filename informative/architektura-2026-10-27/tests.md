# Widok kodu: tests

Wygenerowano py-diagram; ograniczenia i opis: [README](README.md).

```mermaid
classDiagram
    class ProcessSequences {
        + scope_variant
        + scenarios
        +start_at_reachable_prefix(data)
        +apply(candidate)
        +choose_enabled_step(data)
        +attempt_step_and_check_atomic_refusal(data, mutation)
        +all_observed_steps_satisfy_independent_safety()
        +teardown()
    }
    class ExternalScopeSequences {
        + scope_variant
        + scenarios
    }
    class EmptyScopeSequences {
        + scope_variant
        + scenarios
    }

    ProcessSequences <|-- ExternalScopeSequences
    ProcessSequences <|-- EmptyScopeSequences

    class conftest_module {
        <<module>>
        +model()
    }
    class test_change_authorization_module {
        <<module>>
        +scenario()
        +prefix(model, count)
        +transition(model, ident)
        +change(item, question, operation)
        +test_wit5_two_acceptances_keep_first_record_identical(model)
        +test_each_authorization_condition_blocks_independently(model, field, value)
        +test_answer_preserves_binding_and_quote_and_distinguishes_outcome(model, resolution)
        +test_change_answer_requires_explicit_valid_resolution(model, resolution)
        +test_ambiguous_change_answer_does_not_create_decision_or_grant_permission(model)
        +test_invalid_binding_is_rejected_at_creation(model, attributes)
        +test_change_question_cannot_target_uncreated_item(model)
        +test_error_after_consumption_rolls_back_permission_item_and_release(model)
        +test_version_bound_does_not_consume_permission(model)
        +test_w06_priority_and_bounds_keep_accepted_record(model)
        +test_next_release_requires_new_change_not_just_old_acceptance(model)
        +test_change_invalidates_readiness_but_preserves_acceptance(model, count, expected)
        +test_transitive_dependents_suspect_and_t12_opens_bound_request(model)
        +test_model_authorization_expression_is_used(model)
        +test_generated_authorization_matches_independent_oracle(resolution, target, version, operation, consumed)
        +test_supersede_requires_its_own_permission_and_marks_consumption(model)
        +test_consumption_guard_mutant_is_detected_independently_of_version(model)
        +test_old_consent_cannot_be_reused_after_real_second_baseline(model)
        +test_authorized_change_still_requires_user_actor(model, operation, actor)
        +test_t12_question_bound_is_atomic_and_existing_id_is_not_overwritten(model)
        +test_out_of_scope_change_triggers_new_release_through_suspect(model)
        +test_resume_deferred_item_invalidates_current_release(model, phase)
        +test_renaming_transition_ids_preserves_behavior_when_references_are_updated(model)
    }
    class test_e2_diagnostics_module {
        <<module>>
        +test_approved_hardening_blocks_all_counterexamples(model)
        +test_empty_scope_full_execution_respects_global_gates(model, tests_ok, blocking, expected)
    }
    class test_e3_runner_module {
        <<module>>
        +test_research_command_reproduces_evidence(tmp_path)
        +test_help_and_missing_dependency_have_useful_contract(tmp_path)
    }
    class test_evidence_module {
        <<module>>
        +test_each_safety_property_has_executed_mutant_and_clean_baseline(model)
        +test_structural_report_distinguishes_projection_and_coverage(model)
        +test_command_reports_success_without_accepting_stage(tmp_path)
    }
    class test_execution_module {
        <<module>>
        +scenario()
        +prefix(model, scenario, count)
        +event(transition, actor, item)
        +transition(model, ident)
        +test_wit1_reaches_acceptance_with_exact_history(model, scenario)
        +test_replay_is_deterministic_and_does_not_mutate_inputs(model, scenario)
        +test_forbidden_steps_are_atomic(model, scenario, count, attempt, code)
        +test_code_verification_requires_mature_dependencies(model, scenario, dependency, dependency_state)
        +test_approved_dependency_allows_verification_but_not_baseline(model, scenario)
        +test_suspect_blocks_item_gates(model, scenario, count, ident)
        +test_release_question_guard(model, scenario, question_state, blocking, allowed)
        +test_release_completeness_guard(model, scenario, item_state, suspect, allowed)
        +test_external_checks_cannot_be_assumed_true(model, scenario, count, key)
        +test_missing_or_non_simulated_evidence_is_rejected(model, scenario, count)
        +test_unknown_semantics_are_not_ignored_even_in_false_guard(model, scenario)
        +test_unknown_effect_cannot_partially_apply(model, scenario)
        +test_rules_and_initial_values_come_from_yaml_not_transition_ids(model, scenario)
        +test_replay_reports_denial_and_stops(model, scenario)
        +test_evidence_denial_reports_already_evaluated_guard(model, scenario)
        +test_change_without_question_is_reported_without_mutation(model, scenario)
        +test_external_check_requires_actual_boolean(model, scenario, value)
        +test_missing_input_and_typo_fail_explicitly(model, scenario)
        +test_evidence_fields_are_nonempty(model, scenario, count, field)
        +test_pending_release_cannot_be_bypassed(model, scenario)
        +test_version_bound_is_not_reported_as_process_denial(model, scenario)
        +test_observer_is_executed_and_invalid_observer_fails_closed(model, scenario)
        +test_non_simulation_cannot_be_replayed(model, scenario)
        +test_empty_release_scope_can_be_ready_with_global_gates_satisfied(model, scenario)
        +test_readiness_only_checks_items_in_scope(model, scenario)
        +test_generated_code_verification_matches_independent_oracle(des, acceptance_test, suspect, checks, actor)
    }
    class test_execution_mutants_module {
        <<module>>
        +test_guard_oracle_detects_mutant(model, case)
    }
    class test_graph_module {
        <<module>>
        +test_G1_no_structurally_unreachable_state_in_base_model(model, kind)
        +test_G1_detects_missing_approval_transition(model)
        +test_G3_no_structural_dead_end_in_base_model(model, kind)
        +test_G3_detects_removal_of_all_exits_from_deferred(model)
        +test_S10_next_release_is_not_edge_out_of_accepted_record(model)
        +test_G5_reports_every_pair_without_claiming_guard_satisfiability(model)
        +test_G6_reports_missing_annotations_without_inventing_task_outcome_mapping(model)
        +test_G6_reads_outcomes_from_input_model(model)
    }
    class test_hardening_oracles_module {
        <<module>>
        +witness()
        +transition(model, ident)
        +event(ident, item)
        +rejection_cycles(item, count)
        +run(model, events)
        +findings(model, result)
        +executed_mutant(model, mutant, events)
        +test_s14_detects_executed_acceptance_with_late_blocker(model, asked)
        +test_s14_acceptance_question_states(model, state, blocking)
        +test_s14_question_created_after_acceptance_is_not_retroactive(model)
        +test_s15_detects_t10_reset_and_third_historical_rejection(model)
        +test_s15_counts_events_even_when_integer_counter_never_increases(model)
        +test_s15_reset_requires_an_authorized_new_version(model, operation)
        +test_s15_t10_preserves_nonzero_counter_exactly(model)
        +test_s15_t10_cannot_open_another_version_to_evade_history(model)
        +test_s15_same_version_number_on_other_item_has_own_budget(model)
        +test_s15_uses_declared_limit_in_alternative_instance(model)
        +new_version_events(operation)
        +test_s15_new_versions_have_separate_rejection_budgets(model, operation)
        +test_s15_new_version_operation_cannot_reset_same_version(model, operation)
    }
    class test_impact_translation_module {
        <<module>>
        +world()
        +command()
        +test_command_type_and_shape_refusals(model, world, field, value)
        +test_unknown_and_extra_inputs(model, world)
        +test_inactive_unknown_helper_fails_closed(model, world)
        +test_inactive_observer_unknown_effect_fails_closed(model, world)
        +test_empty_quantifier_unknown_body_fails_closed(model, world)
        +test_topology_and_state_effects_refused(model, world, effect)
        +test_cycle_refused(model, world)
        +test_probe_topologies_cannot_be_mixed(model, world)
        +test_literal_preserves_sequence_and_set_distinction()
        +test_model_mutations_are_translated_without_id_dispatch(model, world)
        +test_raw_results_are_not_bound_by_exploration_limits(model, world)
        +test_non_latin1_evidence_is_explicitly_refused()
        +test_unrecognized_semantics_prose_refused(model, world, section, field, inactive)
        +test_release_semantics_shape_refused(model, world, field)
        +test_renamed_semantics_prose_keeps_meaning(model, world)
        +test_question_effect_target_outside_model_variables_refused(model, world, transition, effect)
        +test_question_creation_field_outside_model_variables_refused(model, world, field, expression)
        +test_question_creation_initial_state_is_a_model_variable(model, world)
    }
    class test_loader_module {
        <<module>>
        +test_G0_loads_authoritative_model(model)
        +test_G0_rejects_duplicate_yaml_key(tmp_path)
        +test_G0_rejects_non_mapping_yaml(tmp_path)
        +test_G0_rejects_unknown_transition_reference(model, field, value)
        +test_G0_rejects_unknown_guard_state(model)
        +test_G0_rejects_unknown_dependency(model)
        +test_G0_rejects_missing_section(model)
        +test_G0_rejects_unknown_top_level_section(model)
        +test_G4_rejects_multiple_targets(model)
        +test_G4_rejects_duplicate_transition_id(model)
        +test_G0_round_trip_does_not_depend_on_yaml_key_order(model, tmp_path)
        +test_G0_duplicate_keys_never_silently_overwrite(name, tmp_path_factory)
    }
    class test_model_contract_module {
        <<module>>
        +test_G3_specified_mutant_must_have_dead_end(model)
        +test_G6_model_must_cover_all_outcomes_and_annotate_each_transition(model)
    }
    class test_question_probes_module {
        <<module>>
        +test_new_probe_sets_detect_every_selected_mutant(model, name, count)
        +test_runtime_error_after_record_creation_does_not_commit_record_or_question(model)
        +test_decision_records_do_not_alias_event_or_other_reports(model)
    }
    class test_questions_module {
        <<module>>
        +scenario(name)
        +prefix(model, data, count)
        +question(transition, ident, actor, **kwargs)
        +raise_question(ident, blocking, actor)
        +resolve(ident, answer, actor)
        +definition(model, ident)
        +test_wit2_two_rejections_then_approval_and_acceptance(model)
        +test_rejection_limit_comes_from_yaml_and_mutant_is_observable(model)
        +test_wit4_preserves_fifo_and_only_resolutions_create_records(model)
        +test_question_creation_initializes_declared_variables(model, actor)
        +test_invalid_creation_data_is_not_silently_accepted(model, attributes)
        +test_fifo_with_blocking_priority_and_nonblocking_fallback(model)
        +test_fifo_uses_creation_order_not_question_identifier(model)
        +test_new_blocking_question_keeps_priority_after_ambiguous_answer(model)
        +test_deferring_asked_nonblocking_question_frees_slot_and_keeps_age(model)
        +test_second_asked_is_denied_and_count_mutant_exposes_violation(model)
        +test_fifo_oracle_detects_lifo_mutant(model)
        +test_resolve_requires_explicit_unambiguous_boolean(model, value)
        +test_answer_does_not_leak_to_next_event(model)
        +test_question_decision_requires_evidence(model, missing)
        +test_question_roles_are_enforced(model, transition, actor, count, ident)
        +test_blocking_question_cannot_be_deferred(model)
        +test_resumption_preserves_age_and_does_not_create_decision(model, actor)
        +test_duplicate_and_resolved_question_cannot_be_recreated(model)
        +test_question_bound_does_not_partially_create_record(model)
        +test_question_rules_are_not_dispatched_by_ids(model)
        +test_generated_queue_order_matches_priority_then_creation(flags)
    }
    class test_reachability_module {
        <<module>>
        +test_every_declared_transition_has_executable_reachable_witness(model)
        +test_all_reachability_corpus_steps_satisfy_independent_safety_oracles(model)
        +test_reachability_report_does_not_claim_failed_path_is_a_witness(model)
        +test_baseline_reachability_covers_each_type_and_detects_g2_mutant(model)
        +test_dynamic_generator_can_execute_every_transition_at_reachable_sources(model)
        +test_question_limit_is_reported_as_boundary_with_other_steps_available(model)
        +test_release_limit_is_separate_from_guard_rejection_and_atomic(model)
        +test_version_limit_is_reported_without_mutation(model)
    }
    class test_readiness_matrix_module {
        <<module>>
        +test_readiness_global_gates_matrix(model, empty_scope, tests_ok, blocking, question_state)
    }
    class test_release_findings_module {
        <<module>>
        +ready(model, reviewed)
        +transition(model, ident)
        +test_release_findings_create_blocking_questions_atomically(model, ident, actor, arguments)
        +test_review_empty_findings_is_literal_empty_iteration(model)
        +test_invalid_findings_never_leave_partial_release_or_question(model, fields)
        +test_question_limit_rolls_back_all_findings(model)
        +test_findings_respect_existing_question_age_and_reject_reuse(model)
        +test_findings_execute_referenced_rule_from_yaml_not_hardcoded_p00(model)
        +test_findings_field_is_not_accepted_by_unrelated_transition(model, transition_id)
    }
    class test_replacement_module {
        <<module>>
        +scenario(name)
        +prefix(model, count)
        +transition(model, ident)
        +attempt(model, state, index)
        +test_initial_dependencies_are_independent_values_and_reserve_is_not_created(model)
        +test_wit3_reaches_acceptance_with_exact_impact_and_repaired_links(model)
        +test_old_scenarios_leave_reserve_untouched(model, name)
        +test_create_rejects_invalid_predecessor_without_partial_creation(model, predecessor, code)
        +test_create_rejects_withdrawn_predecessor_and_reuse_of_id(model)
        +test_scope_inclusion_requires_mature_successor(model, field, value)
        +test_scope_inclusion_requires_user(model, actor)
        +test_scope_inclusion_cannot_modify_frozen_release_states(model, release_state)
        +test_scope_keeps_predecessor_and_requires_evidence_and_dependencies_in_scope(model)
        +test_relink_requires_open_draft(model, state_name)
        +test_relink_requires_correct_and_mature_successor(model, field, value)
        +test_relink_requires_scope_and_preserves_version_flags_and_other_edges(model)
        +test_relink_bad_ids_and_edges_are_atomic(model, old, new)
        +test_relink_structural_validation_on_injected_graph(model, damage)
        +test_review_no_impact_blocks_reachable_S4_counterexample(model)
        +test_review_no_impact_waits_for_dependency_review_even_if_baselined(model)
        +test_runtime_failure_after_write_rolls_back_everything(model, index, field)
        +test_version_boundary_does_not_partially_create_successor(model)
        +test_declared_arguments_cannot_be_used_to_edit_other_transitions(model)
        +test_replacement_rules_are_not_dispatched_by_ids(model)
        +test_generated_dependency_review_matches_separate_oracle(maturity, suspect, owner)
        +change_events(item, question)
        +test_impact_follows_current_graph_and_lineage_is_not_a_dependency(model)
        +test_replacement_after_acceptance_preserves_entire_old_release(model)
        +test_relink_requires_record_and_review_reference(model, field)
        +test_wit3_safety_oracles_hold_at_each_step(model)
    }
    class test_safety_module {
        <<module>>
        +scenario(name)
        +transition(model, ident)
        +test_safety_witnesses(model, name)
        +test_safety_requires_complete_contiguous_applied_history(model)
        +mutant_case(model, property_id)
        +test_executed_mutant_violates_independent_oracle(model, property_id)
        +test_old_version_evidence_does_not_authorize_new_version(model, property_id, skip)
        +test_old_release_review_does_not_authorize_new_release(model)
        +test_review_by_author_is_not_independent(model)
        +test_question_frame_preserves_every_authorization_field(model, field, value)
        +test_snapshot_is_exact_not_only_a_version_map(model, field, value)
        +test_authorization_checks_each_conjunct_independently(model, field, value)
        +test_safety_module_does_not_import_execution_helpers()
        +test_s7b_also_rejects_incomplete_products_at_acceptance(model)
    }
    class test_scenario_command_module {
        <<module>>
        +test_new_scenario_command(tmp_path, name, steps, mutants, records)
    }
    class test_stateful_module {
        <<module>>
        +external_change_events()
    }
    class test_structure_proposal_module {
        <<module>>
        +test_G6_accepted_annotations_are_in_authoritative_model(model)
        +test_G6_removing_acceptance_loses_PM_O2(model)
        +test_G3_accepted_mutant_removes_all_exits(model)
    }
    class test_tla_catalog_module {
        <<module>>
        +test_invalid_catalog_command_refused(model, field, value)
        +test_unsupported_catalog_semantics_refused(model, fault)
        +test_catalog_command_reproduces_all_evidence(tmp_path)
        +test_help_and_missing_tool(tmp_path)
        +test_create_binding_must_be_declared(model, fault)
        +test_baseline_evidence_rejects_malformed_records(model)
        +test_history_does_not_infer_approval_from_a_mutated_create(model, tmp_path)
    }
    class test_tla_impact_module {
        <<module>>
        +test_change_requires_matching_unused_consent(model, tmp_path)
        +test_bound_candidate_is_observed_without_consuming_original(model)
        +test_history_is_specific_to_new_version(model, tmp_path)
        +test_compilation_cache_preserves_full_results(model)
        +test_evidence_representative_matches_e2_field_requirements(model)
        +test_impact_full_runner(tmp_path)
        +test_runner_does_not_count_tool_failure_as_counterexample()
    }
    class test_tla_loop_module {
        <<module>>
        +test_context_required_for_global_guard(model)
        +test_unsupported_loop_semantics_rejected(model, change)
        +test_dump_parser_refuses_incomplete_or_unknown_data()
        +test_bounded_graphs_mutants_and_executed_paths(tmp_path)
        +test_oracle_independence_and_model_immutability(model)
        +test_missing_tool_and_help(tmp_path)
        +test_history_monitors_have_their_own_counterexamples(model, tmp_path)
        +test_invalid_context_and_commands_are_refused_before_execution(model, fault)
        +test_evidence_abstraction_does_not_represent_malformed_records(model)
        +test_changed_sources_invalidate_run(monkeypatch)
    }
    class test_tla_projection_module {
        <<module>>
        +inputs()
        +definition(model)
        +check_python(model, cases, transition)
        +run(model, cases, tmp_path, transition)
        +test_baseline_relation_and_complete_frame(tmp_path)
        +test_controlled_data_changes_reach_tlc(variant, tmp_path)
        +test_semantic_mutants_violate_named_oracle(variant, oracle, tmp_path)
        +test_unsupported_semantics_refuses_even_when_disabled(field, value)
        +test_unknown_item_field_not_silently_discarded()
        +test_malformed_dependency_is_readable_projection_error()
    }
    class test_tlc_module {
        <<module>>
        +test_real_tool_accepts_and_finds_counterexample(tmp_path)
        +test_unconfirmed_or_failed_run_is_not_success_or_mutant(code, output)
        +test_missing_or_modified_jar_is_explicit_error(tmp_path)
        +test_actual_timeout_is_not_success(tmp_path)
        +test_invalid_spec_is_tool_error(tmp_path)
    }
    class test_v07_scope_module {
        <<module>>
        +external_change_prefix(model, release_state)
        +test_external_change_invalidates_only_unsigned_release(model, release_state)
        +test_observer_failure_rolls_back_external_change_and_consumed_consent(model, release_state)
    }
    class test_wit1_command_module {
        <<module>>
        +test_command_creates_repeatable_report_without_changing_project(tmp_path)
    }
    class fixtures_e3_catalog_oracle_module {
        <<module>>
        +initial_items()
        +_parameters(budget, initial_version)
        +_validate_items(items)
        +acyclic(items)
        +step(items, command)
        +tla_oracle(budget, initial_version)
        +witness()
    }
    class fixtures_e3_impact_cases_module {
        <<module>>
        +_case(ident, before, cmd, note)
        +_release_case(item, inside, state)
        +cases()
        +_decision(question, resolution)
        +_wrong_change(case)
        +mutants(model)
    }
    class fixtures_e3_impact_oracle_module {
        <<module>>
        +_transition_ids(transition_ids)
        +initial_state(transition_ids)
        +command(operation, item, question, actor, checks, evidence, unambiguous, resolution)
        +dependents(world, item)
        +_validate_command(world, c)
        +step(world, c, transition_ids)
        +prefix_events(transition_ids)
        +prefix_history(transition_ids)
        +prefix_records(transition_ids)
        +witness(transition_ids)
        +tla_oracle(transition_ids)
    }
    class fixtures_e3_loop_oracle_module {
        <<module>>
        +_item(ident, kind, dependencies, state, version, suspect)
        +contexts()
        +_validate_record(record)
        +_validate_context(context)
        +domain(context, depth)
        +oracle_step(context, before, operation, actor, checks, evidence)
        +witness()
    }
```
