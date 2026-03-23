from collections import deque
from copy import copy
from dataclasses import dataclass, is_dataclass
from enum import Enum
from typing import Any, Callable, Deque, Dict, FrozenSet, List, Mapping, Sequence, Set, Tuple, Type, Union
from fastapi.exceptions import RequestErrorModel
from fastapi.types import IncEx, ModelNameMap, UnionType
from pydantic import BaseModel, create_model
from pydantic.version import VERSION as P_VERSION
from starlette.datastructures import UploadFile
from typing_extensions import Annotated, Literal, get_args, get_origin
PYDANTIC_VERSION = P_VERSION
PYDANTIC_V2 = PYDANTIC_VERSION.startswith('2.')
sequence_annotation_to_type = {Sequence: list, List: list, list: list, Tuple: tuple, tuple: tuple, Set: set, set: set, FrozenSet: frozenset, frozenset: frozenset, Deque: deque, deque: deque}
sequence_types = tuple(sequence_annotation_to_type.keys())
if PYDANTIC_V2:
    from pydantic import PydanticSchemaGenerationError as PydanticSchemaGenerationError
    from pydantic import TypeAdapter
    from pydantic import ValidationError as ValidationError
    from pydantic._internal._schema_generation_shared import GetJsonSchemaHandler as GetJsonSchemaHandler
    from pydantic._internal._typing_extra import eval_type_lenient
    from pydantic._internal._utils import lenient_issubclass as lenient_issubclass
    from pydantic.fields import FieldInfo
    from pydantic.json_schema import GenerateJsonSchema as GenerateJsonSchema
    from pydantic.json_schema import JsonSchemaValue as JsonSchemaValue
    from pydantic_core import CoreSchema as CoreSchema
    from pydantic_core import PydanticUndefined, PydanticUndefinedType
    from pydantic_core import Url as Url
    try:
        from pydantic_core.core_schema import with_info_plain_validator_function as with_info_plain_validator_function
    except ImportError:
        from pydantic_core.core_schema import general_plain_validator_function as with_info_plain_validator_function
    Required = PydanticUndefined
    Undefined = PydanticUndefined
    UndefinedType = PydanticUndefinedType
    evaluate_forwardref = eval_type_lenient
    Validator = Any

    class BaseConfig:
        pass

    class ErrorWrapper(Exception):
        pass

    @dataclass
    class ModelField:
        field_info: FieldInfo
        name: str
        mode: Literal['validation', 'serialization'] = 'validation'

        @property
        def alias(self) -> str:
            pass

        @property
        def required(self) -> bool:
            pass

        @property
        def default(self) -> Any:
            pass

        @property
        def type_(self) -> Any:
            pass

        def __post_init__(self) -> None:
            self._type_adapter: TypeAdapter[Any] = TypeAdapter(Annotated[self.field_info.annotation, self.field_info])

        def get_default(self) -> Any:
            pass

        def validate(self, value: Any, values: Dict[str, Any]={}, *, loc: Tuple[Union[int, str], ...]=()) -> Tuple[Any, Union[List[Dict[str, Any]], None]]:
            pass

        def serialize(self, value: Any, *, mode: Literal['json', 'python']='json', include: Union[IncEx, None]=None, exclude: Union[IncEx, None]=None, by_alias: bool=True, exclude_unset: bool=False, exclude_defaults: bool=False, exclude_none: bool=False) -> Any:
            pass

        def __hash__(self) -> int:
            return id(self)

    def get_annotation_from_field_info(annotation: Any, field_info: FieldInfo, field_name: str) -> Any:
        pass

    def _normalize_errors(errors: Sequence[Any]) -> List[Dict[str, Any]]:
        pass

    def _model_rebuild(model: Type[BaseModel]) -> None:
        pass

    def _model_dump(model: BaseModel, mode: Literal['json', 'python']='json', **kwargs: Any) -> Any:
        pass

    def _get_model_config(model: BaseModel) -> Any:
        pass

    def get_schema_from_model_field(*, field: ModelField, schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, field_mapping: Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], separate_input_output_schemas: bool=True) -> Dict[str, Any]:
        pass

    def get_compat_model_name_map(fields: List[ModelField]) -> ModelNameMap:
        pass

    def get_definitions(*, fields: List[ModelField], schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, separate_input_output_schemas: bool=True) -> Tuple[Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], Dict[str, Dict[str, Any]]]:
        pass

    def is_scalar_field(field: ModelField) -> bool:
        pass

    def is_sequence_field(field: ModelField) -> bool:
        pass

    def is_scalar_sequence_field(field: ModelField) -> bool:
        pass

    def is_bytes_field(field: ModelField) -> bool:
        pass

    def is_bytes_sequence_field(field: ModelField) -> bool:
        pass

    def copy_field_info(*, field_info: FieldInfo, annotation: Any) -> FieldInfo:
        pass

    def serialize_sequence_value(*, field: ModelField, value: Any) -> Sequence[Any]:
        pass

    def get_missing_field_error(loc: Tuple[str, ...]) -> Dict[str, Any]:
        pass

    def create_body_model(*, fields: Sequence[ModelField], model_name: str) -> Type[BaseModel]:
        pass
else:
    from fastapi.openapi.constants import REF_PREFIX as REF_PREFIX
    from pydantic import AnyUrl as Url
    from pydantic import BaseConfig as BaseConfig
    from pydantic import ValidationError as ValidationError
    from pydantic.class_validators import Validator as Validator
    from pydantic.error_wrappers import ErrorWrapper as ErrorWrapper
    from pydantic.errors import MissingError
    from pydantic.fields import SHAPE_FROZENSET, SHAPE_LIST, SHAPE_SEQUENCE, SHAPE_SET, SHAPE_SINGLETON, SHAPE_TUPLE, SHAPE_TUPLE_ELLIPSIS
    from pydantic.fields import FieldInfo as FieldInfo
    from pydantic.fields import ModelField as ModelField
    from pydantic.fields import Required as Required
    from pydantic.fields import Undefined as Undefined
    from pydantic.fields import UndefinedType as UndefinedType
    from pydantic.schema import field_schema, get_flat_models_from_fields, get_model_name_map, model_process_schema
    from pydantic.schema import get_annotation_from_field_info as get_annotation_from_field_info
    from pydantic.typing import evaluate_forwardref as evaluate_forwardref
    from pydantic.utils import lenient_issubclass as lenient_issubclass
    GetJsonSchemaHandler = Any
    JsonSchemaValue = Dict[str, Any]
    CoreSchema = Any
    sequence_shapes = {SHAPE_LIST, SHAPE_SET, SHAPE_FROZENSET, SHAPE_TUPLE, SHAPE_SEQUENCE, SHAPE_TUPLE_ELLIPSIS}
    sequence_shape_to_type = {SHAPE_LIST: list, SHAPE_SET: set, SHAPE_TUPLE: tuple, SHAPE_SEQUENCE: list, SHAPE_TUPLE_ELLIPSIS: list}

    @dataclass
    class GenerateJsonSchema:
        ref_template: str

    class PydanticSchemaGenerationError(Exception):
        pass

    def with_info_plain_validator_function(function: Callable[..., Any], *, ref: Union[str, None]=None, metadata: Any=None, serialization: Any=None) -> Any:
        pass

    def get_model_definitions(*, flat_models: Set[Union[Type[BaseModel], Type[Enum]]], model_name_map: Dict[Union[Type[BaseModel], Type[Enum]], str]) -> Dict[str, Any]:
        pass

    def is_pv1_scalar_field(field: ModelField) -> bool:
        pass

    def is_pv1_scalar_sequence_field(field: ModelField) -> bool:
        pass

    def _normalize_errors(errors: Sequence[Any]) -> List[Dict[str, Any]]:
        pass

    def _model_rebuild(model: Type[BaseModel]) -> None:
        pass

    def _model_dump(model: BaseModel, mode: Literal['json', 'python']='json', **kwargs: Any) -> Any:
        pass

    def _get_model_config(model: BaseModel) -> Any:
        pass

    def get_schema_from_model_field(*, field: ModelField, schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, field_mapping: Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], separate_input_output_schemas: bool=True) -> Dict[str, Any]:
        pass

    def get_compat_model_name_map(fields: List[ModelField]) -> ModelNameMap:
        pass

    def get_definitions(*, fields: List[ModelField], schema_generator: GenerateJsonSchema, model_name_map: ModelNameMap, separate_input_output_schemas: bool=True) -> Tuple[Dict[Tuple[ModelField, Literal['validation', 'serialization']], JsonSchemaValue], Dict[str, Dict[str, Any]]]:
        pass

    def is_scalar_field(field: ModelField) -> bool:
        pass

    def is_sequence_field(field: ModelField) -> bool:
        pass

    def is_scalar_sequence_field(field: ModelField) -> bool:
        pass

    def is_bytes_field(field: ModelField) -> bool:
        pass

    def is_bytes_sequence_field(field: ModelField) -> bool:
        pass

    def copy_field_info(*, field_info: FieldInfo, annotation: Any) -> FieldInfo:
        pass

    def serialize_sequence_value(*, field: ModelField, value: Any) -> Sequence[Any]:
        pass

    def get_missing_field_error(loc: Tuple[str, ...]) -> Dict[str, Any]:
        pass

    def create_body_model(*, fields: Sequence[ModelField], model_name: str) -> Type[BaseModel]:
        pass

def _regenerate_error_with_loc(*, errors: Sequence[Any], loc_prefix: Tuple[Union[str, int], ...]) -> List[Dict[str, Any]]:
    pass

def _annotation_is_sequence(annotation: Union[Type[Any], None]) -> bool:
    pass

def field_annotation_is_sequence(annotation: Union[Type[Any], None]) -> bool:
    pass

def value_is_sequence(value: Any) -> bool:
    pass

def _annotation_is_complex(annotation: Union[Type[Any], None]) -> bool:
    pass

def field_annotation_is_complex(annotation: Union[Type[Any], None]) -> bool:
    pass

def field_annotation_is_scalar(annotation: Any) -> bool:
    pass

def field_annotation_is_scalar_sequence(annotation: Union[Type[Any], None]) -> bool:
    pass

def is_bytes_or_nonable_bytes_annotation(annotation: Any) -> bool:
    pass

def is_uploadfile_or_nonable_uploadfile_annotation(annotation: Any) -> bool:
    pass

def is_bytes_sequence_annotation(annotation: Any) -> bool:
    pass

def is_uploadfile_sequence_annotation(annotation: Any) -> bool:
    pass