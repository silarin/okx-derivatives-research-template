# Architecture boundary

The workspace contains one small boundary crate and no research strategy,
exchange transport, recorder, or trading runtime. It is a template for making
the authority of a research project explicit before implementation begins.

Future deterministic research may consume strict external manifests produced
from official OKX archives and credential-free public metadata. Parsing,
instrument isolation, exact Decimal models, chronological splits, simulation,
stress tests, and research decisions remain project-specific. Order execution,
account access, private streams, collateral, leverage, position management, and
Production activation are outside this template's authority.

No persistent public-market collector exists. Official archive coverage must be
checked per exact instrument, product, channel, and date; missing coverage is a
fail-closed research-readiness result, not permission to synthesize data.
