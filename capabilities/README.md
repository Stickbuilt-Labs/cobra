# Capability packages

Composable reference packages for agent construction. These are not executable installers, permission grants or competing skill formats. Each package lists relevant skills, suggested tools/resources, optional routines and verification criteria. Use native supported mechanisms and approved sources.

- [Coordination](coordination/README.md)
- [Operations](operations/README.md)
- [Knowledge](knowledge/README.md)
- [Research](research/README.md)
- [Software development](software-development/README.md)
- [Verification](verification/README.md)

Select the smallest sufficient set. A capability can be shared across archetypes or composed with a domain-specific package. Prefer established Agent Skills packaging for individual skills and documented connectors or tools. Record requested vs approved capabilities in the manifest; never import every package automatically. Do not bundle private data or credentials. Review revisions before adoption.

The optional [versioned package review](../conventions/capability-packages.md) adds source integrity, native dependency checks, prerequisites and bounded execution when using an executable package. Its [worked example](../resources/packages/README.md) preserves existing Agent Skills installation and does not turn this reference catalog into an installer.
