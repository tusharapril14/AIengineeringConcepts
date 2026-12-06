from jinja2 import Environment, FileSystemLoader, select_autoescape
from .tools.schema import tool_catalog
from .config import PROMPTS_DIR


_env = Environment(
    loader=FileSystemLoader(PROMPTS_DIR),
    trim_blocks=True,
    lstrip_blocks=True,
    autoescape=select_autoescape()
)

def render_template(template_name: str, **kwargs) -> str:
    """
    Render a Jinja2 template with the given context.

    Args:
        template_name (str): The name of the template file.
        **kwargs: Additional keyword arguments to pass to the template.

    Returns:
        str: The rendered template as a string.
    """
    template = _env.get_template(template_name)
    return template.render(**kwargs)

def build_system_prompt(*,extra_guidance: str= "")-> str:
    return render_template("system.jinja",
                           tools=tool_catalog(),
                           extra_guidance=extra_guidance
                           )

def build_greeting_prompt()-> str:
    return render_template("greeting.jinja")
