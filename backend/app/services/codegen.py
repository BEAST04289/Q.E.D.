import os
from pathlib import Path

# Map phenomenon names to template files
TEMPLATES = {
    "pendulum": "pendulum.manim.py",
    "projectile": "projectile.manim.py",
    "spring": "spring.manim.py",
    "bouncing_ball": "projectile.manim.py" # Reuse projectile for now
}

class TemplateInjector:
    def __init__(self, template_dir: str = "templates"):
        self.template_dir = Path(template_dir)

    def generate_code(self, phenomenon: str, params: dict) -> str:
        """
        Injects parameters into the appropriate Manim template.
        """
        template_file = TEMPLATES.get(phenomenon)
        if not template_file:
            raise ValueError(f"No template found for phenomenon: {phenomenon}")
            
        path = self.template_dir / template_file
        if not path.exists():
             raise FileNotFoundError(f"Template file not found: {path}")

        with open(path, "r") as f:
            code = f.read()

        # Replace placeholders {{KEY}} with values
        for key, value in params.items():
            placeholder = f"{{{{{key.upper()}}}}}"
            code = code.replace(placeholder, str(value))
            
        return code

# Singleton
injector = TemplateInjector(template_dir=os.path.join(os.path.dirname(__file__), "../../templates"))
