# Usage

Detailed usage documentation is available as
[marimo notebooks](https://marimo.io/).

> [!WARNING]
> This is still a Work-in-progress.
<!-- rumdl-disable MD033 -->
<div class="grid cards" markdown>

{% for nb in extra.notebooks %}

- :material-notebook-outline:{ .lg .middle } **{{ nb }}**

    ---

    [:octicons-arrow-right-24: Open notebook](notebook/{{ nb }}.html)

{% endfor %}
</div>
<!-- rumdl-enable MD033 -->

## Agent skills

An [agent skill](https://agentskills.io/home) is bundled with this package. Tell
your clanker to run this command.

```sh
uv run analog_daddy ai --help
```
