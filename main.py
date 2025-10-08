import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

load_dotenv()
google_api_key = os.environ.get("GEMINI_API_KEY")

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)


def main():
    verbose = False
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    try:
        user_prompt= sys.argv[1]
    except IndexError:
        exit(1)
    
    if len(sys.argv) == 3:
        if sys.argv[2] == "--verbose":
            verbose = True
    
    # print("Hello from agentai!")
    if verbose:
        print(f"User prompt: {user_prompt}")

    client = genai.Client(api_key=google_api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)]),]

    # Attempt a simple content generation
    iteration = 0
    while(True):
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )

        # If the call succeeds without an exception

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)  # type: ignore

        if response.function_calls:
            function_call_info = response.function_calls[0]
            if verbose:
                print(f"Calling function: {function_call_info.name}({function_call_info.args})")
            else:
                print(f" - Calling function: {function_call_info.name}")
            function_call_result = call_function(function_call_info)
            messages.append(function_call_result)
            if function_call_result.parts[0].function_response.response: # type: ignore
                print(f"-> {function_call_result.parts[0].function_response.response}") # type: ignore
            else:
                raise Exception("No function called")
            
        else:
            print(f"Response: {response.text}")
            break

        if verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}") # type: ignore
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}") # type: ignore
        iteration += 1
        if iteration >= 20:
            print("Max iterations reached, exiting.")
            break
    

# def call_function(function_call_part, verbose=False):
#     WORK_DIR = "./calculator"
#     file_path = function_call_part.args["directory"]
#     args = function_call_part.args.get("args")
#     function_name = function_call_part.name

#     if function_name == "get_files_info":
        
#         result = get_files_info(WORK_DIR, file_path)
#     elif function_name == "get_file_content":
#         result = get_file_content(WORK_DIR, file_path)
#     elif function_name == "run_python_file":
#         print(args)
#         result = run_python_file(WORK_DIR, file_path, args)
#     elif function_name == "write_file":
#         result = write_file(WORK_DIR, file_path, args)
#     else:
#         return types.Content(
#             role="tool",
#             parts=[
#                 types.Part.from_function_response(
#                 name=function_name,
#                 response={"error": f"Unknown function: {function_name}"},
#                 )          
#             ],
#         )

#     if verbose:
#         print(f"Function result: {result}")

#     return types.Content(
#     role="tool",
#     parts=[
#         types.Part.from_function_response(
#             name=function_name,
#             response={"result": result},
#         )
#     ],
# )

def call_function(function_call_part, verbose=False):
    WORKING_DIR = "./calculator"
    if verbose:
        print(
            f" - Calling function: {function_call_part.name}({function_call_part.args})"
        )
    else:
        print(f" - Calling function: {function_call_part.name}")
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }
    function_name = function_call_part.name
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    args = dict(function_call_part.args)
    args["working_directory"] = WORKING_DIR
    function_result = function_map[function_name](**args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )



if __name__ == "__main__":
    main()
