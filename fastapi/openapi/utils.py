import http.client
import inspect
import warnings
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Type, Union, cast
from fastapi import routing
from fastapi._compat import GenerateJsonSchema, JsonSchemaValue, ModelField, Undefined, get_compat_model_name_map, get_definitions, get_schema_from_model_field, lenient_issubclass
from fastapi.datastructures import DefaultPlaceholder
from fastapi.dependencies.models import Dependant
from fastapi.dependencies.utils import get_flat_dependant, get_flat_params
from fastapi.encoders import jsonable_encoder
from fastapi.openapi.constants import METHODS_WITH_BODY, REF_PREFIX, REF_TEMPLATE
from fastapi.openapi.models import OpenAPI
from fastapi.params import Body, Param
from fastapi.responses import Response
from fastapi.types import ModelNameMap
from fastapi.utils import deep_dict_update, generate_operation_id_for_path, is_body_allowed_for_status_code
from starlette.responses import JSONResponse
from starlette.routing import BaseRoute
from starlette.status import HTTP_422_UNPROCESSABLE_ENTITY
from typing_extensions import Literal
validation_error_definition = {'title': 'ValidationError', 'type': 'object', 'properties': {'loc': {'title': 'Location', 'type': 'array', 'items': {'anyOf': [{'type': 'string'}, {'type': 'integer'}]}}, 'msg': {'title': 'Message', 'type': 'string'}, 'type': {'title': 'Error Type', 'type': 'string'}}, 'required': ['loc', 'msg', 'type']}
validation_error_response_definition = {'title': 'HTTPValidationError', 'type': 'object', 'properties': {'detail': {'title': 'Detail', 'type': 'array', 'items': {'$ref': REF_PREFIX + 'ValidationError'}}}}
status_code_ranges: Dict[str, str] = {'1XX': 'Information', '2XX': 'Success', '3XX': 'Redirection', '4XX': 'Client Error', '5XX': 'Server Error', 'DEFAULT': 'Default Response'}

def get_openapi_security_definitions(flat_dependant: Dependant) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    pass

def get_openapi_operation_parameters(*, all_route_params: Sequence[ModelField], schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, field_mapping: Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], separate_input_output_schemas: bool=True) -> List[Dict[str, Any]]:
    pass

def get_openapi_operation_request_body(*, body_field: Optional[ModelField], schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, field_mapping: Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], separate_input_output_schemas: bool=True) -> Optional[Dict[str, Any]]:
    pass

def generate_operation_id(*, route: routing.APIRoute, method: str) -> str:
    pass

def generate_operation_summary(*, route: routing.APIRoute, method: str) -> str:
    pass

def get_openapi_operation_metadata(*, route: routing.APIRoute, method: str, operation_ids: Set[str]) -> Dict[str, Any]:
    pass

def get_openapi_path(*, route: routing.APIRoute, operation_ids: Set[str], schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, field_mapping: Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], separate_input_output_schemas: bool=True) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    pass

def get_fields_from_routes(routes: Sequence[BaseRoute]) -> List[ModelField]:
    pass

def get_openapi(*, title: str, version: str, openapi_version: str='3.1.0', summary: Optional[str]=None, description: Optional[str]=None, routes: Sequence[BaseRoute], webhooks: Optional[Sequence[BaseRoute]]=None, tags: Optional[List[Dict[str, Any]]]=None, servers: Optional[List[Dict[str, Union[str, Any]]]]=None, terms_of_service: Optional[str]=None, contact: Optional[Dict[str, Union[str, Any]]]=None, license_info: Optional[Dict[str, Union[str, Any]]]=None, separate_input_output_schemas: bool=True) -> Dict[str, Any]:
    pass