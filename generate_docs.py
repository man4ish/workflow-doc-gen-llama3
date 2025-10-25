import subprocess

# Load workflow script
with open("example_workflow.nf", "r") as f:
    workflow_script = f.read()

# Create the prompt
prompt = f"""
You are a bioinformatics documentation assistant.
Generate clear, structured, reproducible documentation for this workflow.
Include:
- Process names
- Inputs and outputs
- Tools used
- Short descriptions of each step
- Simple text-based data flow diagram

Workflow Script:
{workflow_script}
"""

# Run LLaMA 3 via Ollama CLI using subprocess
result = subprocess.run(
    ['ollama', 'run', 'llama3:latest'],
    input=prompt,
    text=True,
    capture_output=True
)

# Save documentation
with open("docs/example_workflow.md", "w") as f:
    f.write(result.stdout)

print("Documentation generated in docs/example_workflow.md")
