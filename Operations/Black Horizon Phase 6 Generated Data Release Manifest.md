# Phase 6 Generated Data Release Manifest

Generated: `2026-06-01T13:42:15Z`

This is the Release Candidate Flight generated-data manifest. It names the generated artifacts, truth lanes, Unity copy status, and the blocked/future-authority boundary for the current RC package.

## Summary

- Hub artifacts: `77`
- Included artifacts: `77`
- Unity copied artifacts: `75`
- Runtime / proposal / lore / future-authority / blocked: `21` / `34` / `5` / `16` / `1`
- Unity hash matches: `73`
- Unity hash omitted self-reference records: `2`
- Missing sources: `0`
- Missing Unity copies: `0`
- Mismatched Unity copies: `0`
- Physical-phone acceptance claimed: `false`
- Blocking failures: `0`

## Truth Lane Policy

- `verified_runtime` -> `rc_runtime_proof`: Safe to present as implemented prototype/runtime proof when paired with evidence and review context.
- `generated_proposal` -> `rc_generated_proposal`: Safe to inspect as generated/staged material; do not imply live/canon authority.
- `lore_frame` -> `rc_lore_context`: Use for explanation and onboarding, not as operational authority.
- `future_authority` -> `authority_gated`: Requires recorded grant, rollback notes, redaction, and verification before any write/promotion claim.
- `blocked` -> `blocked_proof`: Keep visible as blocked; do not accept as RC runtime proof without required external artifacts.

## Artifact Index

- `build_recipe_validation_report` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `module_library` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `orbit_epic_clock` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `ship_cards_draft` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `crew_duty_replay` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase4_agent_crew_duty_replay_ui` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `fleet_manifest` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `room_panel_presets` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `node_runtime_state` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase4_end_to_end_node_duty_loop` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase4_runtime_service_readonly_handshake_pack` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_direct_api_parity_map` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_first_party_unity_tests` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_hapa_space_feature_parity_matrix` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_one_command_operator_launch` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_unity_docs_viewer_surface` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `operator_telemetry_dashboard_v1` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_omitted_self_referential_record`
- `phase5_live_telemetry_control_plane_alpha` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase5_unity_operator_alpha_scene_hardening` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase6_demo_scene_polish_pass` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `phase6_unity_play_mode_proof_refresh` / `verified_runtime` / `rc_runtime_proof` / Unity `hash_matched`
- `build_recipe_candidates` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `build_recipe_promotion_dry_run` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `procedural_fleet_builder_v2` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase3b_orbit_epic_progress_binding_v2` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `anvil_lance_card_export` / `generated_proposal` / `rc_generated_proposal` / Unity `not_applicable`
- `phase5_ship_card_deck_builder_alpha` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_content_capture_pipeline_alpha` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_operator_demo_recording_pack` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase3b_crew_duty_scheduler_v1` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_agent_crew_ops_console_alpha` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase3b_fleet_scale_questkeeper_slice` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_fleet_scale_source_inventory` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `interior_art_pass_v1` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase3b_ship_interior_capability_panels_v2` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `runtime_interior_cockpit_pass` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `black_horizon_match_loop_v1` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `black_horizon_match_loop_v2_playability` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `game_match_layer` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase4_playable_match_loop_v3` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_canon_game_loop_playtest_rules` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_canon_match_playtest_session` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase4_operator_demo_capture_v1` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_operator_alpha_demo_route` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_human_demo_flight_script` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase3b_cross_device_replay_capture_protocol` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_release_rollback_smoke_suite` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_generated_data_release_manifest` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_omitted_self_referential_record`
- `phase6_human_handoff_wiki_index` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_release_candidate_cutline` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_review_burn_down_evidence_pack` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_risk_register_and_rollback_pack` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase6_source_roadmap_extract_closeout` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase5_stack_parity_product_audit` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `janus_world_state_bridge` / `generated_proposal` / `rc_generated_proposal` / Unity `hash_matched`
- `phase4b_canon_orbit_artifact_promotion_pack` / `lore_frame` / `rc_lore_context` / Unity `hash_matched`
- `phase4_repo_to_ship_rulebook_v1` / `lore_frame` / `rc_lore_context` / Unity `hash_matched`
- `consul_decision_node_mechanics_v1` / `lore_frame` / `rc_lore_context` / Unity `hash_matched`
- `operator_onboarding_content_pack_v2` / `lore_frame` / `rc_lore_context` / Unity `hash_matched`
- `operator_onboarding_ten_minute_lore_v1` / `lore_frame` / `rc_lore_context` / Unity `hash_matched`
- `black_horizon_adr_pack` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase3b_janus_anvil_lance_live_readiness_gates` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase3b_promotion_workbench_v2_authority_dry_run` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4_janus_anvil_lance_authority_request_pack` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_anvil_lance_live_dataset_promotion` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_asset_kit_prefab_library_promotion` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_authority_operation_ledger` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_generated_ship_prefab_promotion_pipeline` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_janus_worldstate_live_write_pilot` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_live_node_service_call_pilot` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_release_branch_rollback_runbook` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_secret_profile_redaction_harness` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `phase4b_unity_persistence_promotion_pilot` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `asset_kit_promotion_protocol` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `build_recipe_promotion_protocol` / `future_authority` / `authority_gated` / Unity `hash_matched`
- `mvp_release_candidate_manifest` / `future_authority` / `authority_gated` / Unity `not_applicable`
- `phase5_physical_phone_controller_alpha_gate` / `blocked` / `blocked_proof` / Unity `hash_matched`

## Blocked And Future Authority

- Blocked artifacts: `phase5_physical_phone_controller_alpha_gate`
- Future-authority artifacts: `16` records

## Safety

- This slice writes generated JSON/schema/markdown/report mirrors only.
- It performs `0` credential reads, `0` live service calls, `0` dataset writes, `0` prefab writes, `0` persistent scene writes, `0` canon promotions, `0` generated asset promotions, `0` Review Gate decisions, `0` physical-phone acceptance claims, `0` destructive cleanup, and `0` paid external actions.
