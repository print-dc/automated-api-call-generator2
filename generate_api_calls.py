import yaml
import os

def load_openapi_yaml(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

def generate_python_code(method, path):
    method = method.lower()
    url = f"http://localhost:8000{path}"
    return f'''import requests

response = requests.{method}("{url}")
print("Status Code:", response.status_code)
print("Response:", response.text)
'''

def generate_js_code(method, path):
    method = method.upper()
    url = f"http://localhost:8000{path}"
    return f'''fetch("{url}", {{
    method: "{method}"
}})
.then(response => response.text())
.then(data => {{
    console.log("Response:", data);
}})
.catch(error => {{
    console.error("Error:", error);
}});
'''

def list_and_generate_code(spec):
    paths = spec.get("paths", {})
    output_dir = "generated_code"
    os.makedirs(output_dir, exist_ok=True)

    for path, methods in paths.items():
        for method in methods:
            clean_path = path.strip("/").replace("/", "_")
            base_name = f"{method}_{clean_path}" if clean_path else method

            # Generate Python file
            py_code = generate_python_code(method, path)
            with open(os.path.join(output_dir, f"{base_name}.py"), "w") as f:
                f.write(py_code)

            # Generate JavaScript file
            js_code = generate_js_code(method, path)
            with open(os.path.join(output_dir, f"{base_name}.js"), "w") as f:
                f.write(js_code)

            print(f"Generated {base_name}.py and {base_name}.js")

if __name__ == "__main__":
    file_path = "api.yaml"  # Change if needed
    try:
        spec = load_openapi_yaml(file_path)
        list_and_generate_code(spec)
    except Exception as e:
        print("Failed to load or generate code:", e)