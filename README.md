# chat-pstack

One ChatGPT and Codex skill for working through software changes from a concrete example to a verified result. Start with the task in ordinary language or name a specific playbook.

> @chat-pstack The cart doubles quantities after a retry. Reproduce it, fix the cause, and show the regression test.

> @chat-pstack Use hillclimb to lower p95 search latency below 150 ms without increasing memory. Stop after five trials.

> @chat-pstack Review this stack for merge readiness. Leave the branches unchanged.

## Install

The complete skill lives in [skills/chat-pstack](skills/chat-pstack/SKILL.md). Keep its references and agents directories together. No runtime dependencies or provider settings are required.

In a ChatGPT workspace with Skills, attach the skill folder or provide access to this repository and ask ChatGPT to install the personal skill from `skills/chat-pstack`. Check your Skills directory for Chat Pstack. In Codex, invoke it with `$chat-pstack` after installation.

For repository-local use, copy the skill folder into your project's `.agents/skills/` directory. For a plain chat without skill support, attach SKILL.md and the relevant reference and ask ChatGPT to follow them for that conversation.

## Scope

This is a condensed, independently written adaptation of [Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack). It follows the upstream README, poteto-mode instructions and all 22 playbooks. It covers the 22 playbook topics in four guides, with a fifth guide for named helpers. It does not mirror every upstream file or implementation.

Editor menus, plugin setup, vendor model selection, background workers and automatic review integrations are omitted. The skill uses tools available in the current chat. It can draft a PR without write access and distinguishes an unrun check from a passing one. It grants no repository permissions.

## Checks

Run `python check.py` from the repository root with Python 3.10 or newer. This checks the package structure, routing, helper references and editor-specific wording. It does not install the skill.

## Attribution

Based on pstack by Lauren Tan, distributed under the [MIT License](LICENSE).
