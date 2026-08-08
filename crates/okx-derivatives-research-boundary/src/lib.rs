#![forbid(unsafe_code)]

//! Compile-time declarations for this repository's research-only boundary.
//!
//! This crate intentionally contains no transport, exchange account, strategy,
//! margin, position, or order implementation.

/// Committed code is research-only and cannot authorize trading.
pub const TRADING_AUTHORITY: bool = false;
/// Normal data acquisition is restricted to official public OKX sources.
pub const PUBLIC_OFFICIAL_DATA_ONLY: bool = true;
/// A governed programme must keep confirmation data sealed during discovery.
pub const CONFIRMATION_DATA_OPENED_DURING_DISCOVERY: bool = false;
/// Persistent public-market collectors are outside the repository boundary.
pub const COLLECTOR_AUTHORITY: bool = false;

/// Boundary labels embedded in external research governance artifacts.
#[must_use]
pub const fn boundary_labels() -> [&'static str; 4] {
    [
        "research_only",
        "credential_free",
        "official_public_data",
        "no_trading_authorization",
    ]
}

#[cfg(test)]
mod tests {
    use super::*;

    const _: () = {
        assert!(!TRADING_AUTHORITY);
        assert!(PUBLIC_OFFICIAL_DATA_ONLY);
        assert!(!CONFIRMATION_DATA_OPENED_DURING_DISCOVERY);
        assert!(!COLLECTOR_AUTHORITY);
    };

    #[test]
    fn repository_boundary_is_fail_closed() {
        assert_eq!(
            boundary_labels(),
            [
                "research_only",
                "credential_free",
                "official_public_data",
                "no_trading_authorization",
            ]
        );
    }
}
