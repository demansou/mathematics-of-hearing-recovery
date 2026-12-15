import Hearing
import Hearing.Molecular
import Hearing.Graph
import Hearing.Transfer
import Hearing.Hypotheses
import Hearing.Decisions

-- A dependency audit for the main results. Inspect with lake env lean Audit.lean.
#print axioms Hearing.flow_deriv
#print axioms Hearing.flow_bounds
#print axioms Hearing.recovery
#print axioms Hearing.finite_repair
#print axioms Hearing.midpoint
#print axioms Hearing.error_floor
#print axioms Hearing.five_dB
#print axioms Hearing.exposure_bounds
#print axioms Hearing.endpoint_blocks
#print axioms Hearing.no_exposure_classifier
#print axioms Hearing.capped_budget
#print axioms Hearing.attaining_stages
#print axioms Hearing.identify

#print axioms Hearing.Graph.atomic_contact
#print axioms Hearing.Graph.nearest
#print axioms Hearing.Graph.contact_monotone
#print axioms Hearing.Graph.common_contacts
#print axioms Hearing.Graph.serine_switch
#print axioms Hearing.Graph.shortest_witness
#print axioms Hearing.Graph.strongest_overlap
#print axioms Hearing.Molecular.binding_iff
#print axioms Hearing.Molecular.saturation
#print axioms Hearing.Molecular.more_agonist
#print axioms Hearing.Molecular.more_competitor
#print axioms Hearing.Molecular.coupled_flow
#print axioms Hearing.Molecular.steady
#print axioms Hearing.Molecular.lower_iff
#print axioms Hearing.Molecular.fixed_support
#print axioms Hearing.Molecular.reversal
#print axioms Hearing.Transfer.ambiguous
#print axioms Hearing.Transfer.decode
#print axioms Hearing.Transfer.feasible
#print axioms Hearing.Transfer.sensitivity
#print axioms Hearing.Transfer.comparison
#print axioms Hearing.Transfer.increasing_iff
#print axioms Hearing.Transfer.turning_example
#print axioms Hearing.Transfer.interaction
#print axioms Hearing.Transfer.mediation
#print axioms Hearing.Hypotheses.negative_loss
#print axioms Hearing.Hypotheses.row_interval
#print axioms Hearing.Hypotheses.common_interval
#print axioms Hearing.Hypotheses.calibration_exists
#print axioms Hearing.Hypotheses.example_excluded
#print axioms Hearing.Hypotheses.offset_bound
#print axioms Hearing.Hypotheses.masking_iff
#print axioms Hearing.Decisions.common_budget
#print axioms Hearing.Decisions.six_month_budget
#print axioms Hearing.Decisions.switch_scale
#print axioms Hearing.Decisions.no_rebound
#print axioms Hearing.Decisions.discordance
#print axioms Hearing.Decisions.fourth
