# Constitutional Authority Simulator

**Hosted app:** [Agentic AI Authority Simulator](https://agentic-ai-simulator.streamlit.app/). The hosted page's tab title was still the retired label at the last browser check; source-to-host parity requires a Streamlit Community Cloud reboot/redeploy and a fresh visual check.

**Contribution class:** Software artifact + design demonstration  
**Status:** Local interface updated; hosted title and access configuration must be verified after deployment  
**Evidence level:** Local executable reference; CI/clean-checkout validation pending.

This synthetic walkthrough maps institutional-authority concerns to bounded agent-action controls. It is a compact conformance model for delegation attenuation, evidence provenance, reviewer independence, policy-change separation, and execution-time revalidation.

## Run

~~~bash
python examples/constitutional-authority-simulator/constitutional_authority_demo.py
python -m pytest -q tests/test_institutional_authority.py
~~~

No third-party dependency is required by the reference module or demo.

## Demonstrated sequence

1. An organization issues a scoped grant to an agent.
2. The agent attenuates that grant to a subordinate worker.
3. Ten synthetic requests are recorded at intake; filtering decisions preserve a reason and rule identifier.
4. A separate reviewer examines evidence and approves one request.
5. The execution gate checks evidence, review identity, request binding, and the complete current delegation chain.
6. Self-approval is rejected.
7. Conflicting or missing evidence is referred rather than treated as permission.
8. Revocation of an ancestor grant invalidates the child grant at execution.
9. A policy-boundary change cannot be approved by its proposer.

## Model limits

- Identity strings are fixtures, not authenticated identities.
- Grants are in-memory records, not signed capabilities or a cryptographic delegation protocol.
- The evidence gateway is append-only by convention only. It does not provide immutable storage, signatures, or independent custody.
- Reviewer separation is a procedural check, not proof of competence, independence, or good faith.
- Filtering visibility requires an independently trustworthy intake source. If the same privileged actor can rewrite intake and filter records, omissions can be hidden.
- The model does not prove political legitimacy, moral correctness, or organizational constitutional legitimacy.
- No real CRM, identity provider, agent runtime, external audit service, or distributed consistency guarantee is integrated.

A successful local test run establishes only the tested behavior of this finite model.


## Interactive Streamlit interface

The Streamlit UI is in `app.py`. It provides selectable execution scenarios, a decision trace, an intake/filter ledger view, and a policy-boundary review check. The rule engine calls the repository's reference model directly and uses synthetic fixture identities only. An optional Groq explanation can describe the result; it is read-only and cannot alter the deterministic decision.

Install and run it from the repository root:

```bash
python -m pip install -r examples/constitutional-authority-simulator/requirements-dashboard.txt
streamlit run examples/constitutional-authority-simulator/app.py
```

To enable the optional explanation, configure both `GROQ_API_KEY` and a strong `APP_ACCESS_PASSWORD` in Streamlit Community Cloud → App settings → Secrets. `GROQ_MODEL` is optional and defaults to `openai/gpt-oss-120b`. The deterministic simulator remains public, but the paid Groq explanation is locked when `APP_ACCESS_PASSWORD` is absent and requires that shared password when configured. This is a casual-access gate, not per-user identity or production authentication. Never commit API keys or passwords. The UI is not an authenticated authorization service. It does not authenticate identities, persist grants, or provide tamper-evident audit storage. The model-level scenario tests are in `tests/test_authority_simulator_scenarios.py`.


## Hosted deployment verification

Use the following Streamlit Community Cloud settings:

- Repository: `Hrithikesh-Computer/production-agentic-ai`
- Branch: `main`
- Main file: `examples/constitutional-authority-simulator/app.py`
- Dependencies: root `requirements.txt`

The current source title is **Agentic AI Authority Simulator**. If the hosted page still shows the older **Agentic AI Control Centre** title, confirm the app points to `main` and the main-file path above, then reboot/redeploy it from the Community Cloud app settings. Verify the updated title and three-step explanation in an incognito browser.

The deterministic simulator requires no secrets. Only the optional Groq explanation requires both `GROQ_API_KEY` and `APP_ACCESS_PASSWORD`; it remains read-only. The shared password is not named-user authentication and must never be committed to Git.
