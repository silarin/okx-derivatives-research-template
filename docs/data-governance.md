# Data governance

Before opening a programme's data, an external strict governance artifact must
freeze the exact instrument, discovery begin/end, confirmation begin/end,
classification, permitted official sources, parser revision, and
`confirmationDataOpened = false`.

Discovery and confirmation periods must not overlap. Confirmation payloads may
not be downloaded, extracted, opened, hashed, counted, or summarized during
discovery. Catalogue metadata may be inspected without opening payload bytes.

Official archive acquisition must verify exact channel and date coverage,
stream through reviewed byte bounds, reject unsafe paths and links, validate
instrument/date/schema/Decimal fields, and atomically finalize one external
create-new manifest. Existing files are never overwritten.

Archive-unobservable local receive time, network latency, reconnects,
backpressure, and process-local loss remain explicitly unobservable rather than
zero. A missing required archive fails readiness. No predecessor or synthetic
series may silently replace current-product evidence.
