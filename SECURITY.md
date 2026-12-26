# Security policy

## Authorization to test live services

Only the Original Writer project owner and website operator, GitHub user
[nhatminh0815](https://github.com/nhatminh0815), is authorized to conduct
security testing against the project's live websites. Security checks
performed by automated tools under the owner's control are part of the
owner's testing.

This restriction applies to both official website addresses:

- https://original-writer.github.io/
- https://nhatminh0815.github.io/Original-Writer/

There is no public penetration-testing, vulnerability-discovery, or bug
bounty authorization. Do not conduct active vulnerability probing,
automated security scanning, exploitation, denial-of-service testing,
credential testing, or other security testing against the live websites
or project-controlled accounts and infrastructure without the owner's
express written authorization. Publication of source code and this policy
does not grant such authorization.

Ordinary website use, passive review of publicly available source code,
and lawful testing of your own local copy or independently controlled
deployment remain distinct from testing the live service. The project's
MIT license remains unchanged.

## Reporting a security concern

If you notice a potential vulnerability during ordinary use or passive
source review, do not attempt to confirm it against the live websites.
Report it privately using
[GitHub's vulnerability reporting form](https://github.com/nhatminh0815/Original-Writer/security/advisories/new).
Include the relevant source location, observed behaviour, and any
non-invasive evidence. Do not include secrets or other people's data.
Do not post exploit details in public issues or pull requests.

No bounty or reward is offered, and reporting does not authorize further
testing.

## Security scope

The project distributes static website assets and independent Agent Skill
ZIP packages. Its security boundaries include the protected source
repository, build and deployment workflows, asset selection, browser-side
content security policy, and the integrity of the downloadable packages.

Preserve fixed allowlisted asset URLs, text-only rendering of translations,
minimal workflow permissions, and the separation between website assets
and installed skill files. Treat query parameters, browser storage,
translations, and other externally supplied data as untrusted. Findings
that could compromise source or deployment integrity, execute unexpected
code, disclose secrets, or alter downloads are relevant and should be
reported privately. This policy does not suppress legitimate defensive
findings in owner-controlled tests.
