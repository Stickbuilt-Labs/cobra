# Review, install or adopt COBRA

## Use one message without installing anything

Use the [review prompt](README.md#review-an-existing-workspace) to assess an existing setup. Provide [the audit instructions](skills/cobra-audit/SKILL.md) directly if your agent cannot read GitHub. Review ends with a report. You can also pick [one practice](resources/practices/README.md) without creating a workspace.

For workspace or organizational adoption, use the [setup prompt](README.md#get-started-with-one-message) and the applicable [implementation guide](implementations/README.md).

## Install a portable skill

Installation is a separate change to your environment. If you want a reusable skill and your harness supports the [Agent Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), choose the one command that fits your goal. Read the limitations below before running it in the intended project.

### Review an existing workflow

```sh
npx skills add Stickbuilt-Labs/cobra --skill cobra-audit
```

Ask “Use cobra-audit to review my current handoff. Keep the review read-only.” The [audit package](skills/cobra-audit/SKILL.md) includes its own checklist and example. No bootstrap is required.

### Set up a workspace or attach an executor

```sh
npx skills add Stickbuilt-Labs/cobra --skill cobra-bootstrap
```

Ask “Use cobra-bootstrap to guide me through adopting COBRA.” Follow the same approval and verification steps as the prompt-only path.

### Installer limitations

The CLI requires its documented Node.js environment. Review the CLI package and source before execution; select only the intended agent and project scope. Do not use automatic confirmation or install every skill by default. The command uses a third-party installer with its own network requests and telemetry settings; see its [documentation](https://github.com/vercel-labs/skills#telemetry). COBRA feedback remains off regardless of installer telemetry settings.

For reproducibility, replace the repository source with a reviewed release tag or full commit using the documented `owner/repo@revision` syntax and pin the CLI version according to your deployment policy. The unpinned examples follow the current public branch. A harness with native skill import can use the reviewed directory for [cobra-audit](skills/cobra-audit/) or [cobra-bootstrap](skills/cobra-bootstrap/) instead.

Installation alone grants no authority, creates no agents and activates no routines. Discovery and execution vary by harness. End-to-end installation tests remain pending for both skills. If unsupported, use the matching prompt.

## Retrieve the reference repository

```sh
git clone https://github.com/Stickbuilt-Labs/cobra.git
```

This creates a local reference checkout. Review and pin the intended revision, then start at README.md and choose the file for your intended scope. Keep private workspace governance and records outside a public checkout. Do not copy every document into persistent agent context.

## Updates and removal

Review upstream changes before adoption. Updating or removing the skill or checkout does not automatically amend a charter, alter any running routines or remove local governance. Use the native skill manager or remove the reviewed reference checkout when no longer needed. Independently disable any locally approved feedback routine or other integration you no longer want.

## Existing CORA installations

Review [migration](MIGRATION.md). The preferred skill is now `cobra-bootstrap`; the old `cora-bootstrap` entry point remains a compatibility reference. The canonical repository is now `Stickbuilt-Labs/cobra`; use the current URL in new installations. Do not automatically enable new agents, tools or feedback during an upgrade.
