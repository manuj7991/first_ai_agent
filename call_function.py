from google.genai import types

from functions.get_files_info import schema_get_files_info,get_files_info
from functions.get_file_content import schema_get_file_content,get_file_content
from functions.run_python_file import schema_run_python_file,run_python_file
from functions.write_file import schema_write_file,write_file


function_name_dict = {
    'write_file': write_file,
    'run_python_file': run_python_file,
    'get_file_content': get_file_content,
    'get_files_info': get_files_info,
}

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)


def call_function(function_call_part, verbose=False):

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    params = dict(function_call_part.args)
    params['working_directory'] = './calculator'
    function_name = function_call_part.name
    if function_name not in function_name_dict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    function_result = function_name_dict.get(function_name)(**params)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )


