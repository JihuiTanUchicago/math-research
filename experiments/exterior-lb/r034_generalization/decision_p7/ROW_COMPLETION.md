# R034: exact row completion and monotone coefficient refinement

Over F2 write each quadratic factor as P+L, where P is its part on the 21 pure variables and L contains all monomials involving x0 or x1, including x0*x1. Let pi retain quartets containing either row variable. There are 2*C(21,3)+C(21,2)=2870 such coordinates. For fixed L, all row equations are exactly

    H_L(P) = Q + pi(sum L_A L_B),
    H_L(P) = pi(sum(P_A L_B + L_A P_B)).

Indeed every P_A P_B is pure. In the archived rank gauge only rho pure slots can be nonzero. Row completion allows arbitrary coefficients on all 210 edges of each such slot. Ignoring additional gauge constraints at this stage only enlarges the completion space.

## How a failed completion produces an unrestricted refinement

Eliminate the affine system over F2 while tracking row operations. A row (0,1) gives a quartet support S annihilating every column of H_L and with odd evaluation on the right side. For the recorded L, every choice of P therefore has odd residual on S. For any true solution, with *any* L, the residual is zero on every coordinate, hence its parity on S is zero. Asserting this last equality with both sides' factor coefficients symbolic removes the failed fiber and preserves every true solution. The support may include quartets with both row variables. An independent checker evaluates the constant and each allowed pure basis direction directly. Consistency of the linear system is only a necessary test for the full quartic system.

For either joint refinement mode every rejected candidate also activates at least one previously deferred genuine coefficient equation. For an affine obstruction at least one coordinate in its support is violated since the residual parity there is odd. For other rejected candidates a violated coefficient is found by full multiplication. Previously asserted equalities hold on a returned model. Therefore a continuation has at most D such rejections when D coefficients are deferred initially. This bounds iterations, with no bound on the duration of an individual SAT call. An optional checkpoint after N processed candidates saves an explicit UNKNOWN with its own reason.

## Compressing existing cubic cuts

For each permitted pure slot the old cut is an OR of linear parities on the mixed coefficients of its partner. A point makes every parity zero exactly when it annihilates their row span. Replacing the list by a basis of that span gives an equivalent disjunction. Substituting known zeros preserves equivalence. check_joint_basis.py independently constructs the original contractions and checks the emitted row spaces. Across 68 saved certificates this reduces 34610 parity tests to 2384 prior to forced-zero substitutions. This counts tests and does not measure runtime.

## Scope and reproduction

The old cubic test accepts all four uniform scalar masks in each calibrated parameter. Adding the two-row coordinates catches lambda 3 mask zero with one quartet and mask three with eight. The lambda 2 zero mask passes, and the solver reproduces LB39. check_row_completion.py verifies the new obstruction on an unrestricted rank-fourteen candidate as well. Eight recovered long-budget processes ended with partial logs. row-interrupted.zip contains their actual logs and samples. Their nominal budgets do not establish completed timeouts.

Run from this directory:

    python check_joint_basis.py
    python check_row_completion.py rc14-prefix 14
    python check_lb39_span.py rc-now2.log
    python audit_template.py

For a frozen frontier run row_frontier.py in a fresh copy without row-batch/. It runs each pending leaf with its own rank, word prefix and owner constraints. Each job uses seven exact quartic parities, twelve recorded off-target coordinates (row-start.json), up to eight new candidates, and a separate 1800-second timeout. collect_row_frontier.py multiplies each recorded model, verifies obstruction constants and pure columns, checks the new coefficients against the actual residual and audits the cover before replacing frontier.json. For a longer continuation use resume.py --checkpoint row-batch/job00.log --seconds 3600 from the merged frontier. The model quota applies only to the batch. Finite programmatic checks have not received external audit.

## Frozen-frontier measurements

All 54 pending leaves reached their eight-candidate checkpoint. Independent expansion verified all 432 affine obstructions and 1728 newly activated coordinate equalities (32 per leaf). Of the 432 certificates, 270 use at least one two-row-variable coordinate. compare_row_obstructions.py tests whether that extra information was needed: every one of the 432 assignments also fails the cubic-only test. Thus this batch provides no incremental rejection over that baseline. The uniform-mask controls above do exhibit strict improvement. The long continuation consequently runs the compact cubic check first and invokes full row completion only on a cubic pass. No rank or prefix was closed.

continue_row_job.py replays the applicable archived cuts and coordinate assertions before entering the long run. At the rank-nine all-threes parent it uses only parent-domain traces. At the owner-restricted children it may also use the valid parent cuts. Each worker owns a checkout. SAT requires original-algebra multiplication and exact pure-rank verification. An UNSAT report is subject to certification.
