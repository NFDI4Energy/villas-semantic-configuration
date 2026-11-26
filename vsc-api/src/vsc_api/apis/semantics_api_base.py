# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field, StrictBytes, StrictStr
from typing import Optional, Tuple, Union
from typing_extensions import Annotated
from vsc_api.models.villas_config import VillasConfig


class BaseSemanticsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseSemanticsApi.subclasses = BaseSemanticsApi.subclasses + (cls,)
    async def semantify_file(
        self,
        body: Annotated[Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]], Field(description="The binary string containing the JSON file")],
        output_mime_type: Optional[str],
    ) -> bytes:
        """This endpoint takes an octet-stream or json string and attempts to parse it. Then the conversion to RDF is performed. The result can be one of the available RDF serializations. The serialization format can be decided via the output-mime-type query parameter. (getting the accept header in the generated code is a hassle so the query parameter was used as workaround)."""
        ...


    async def semantify_json(
        self,
        villas_config: Annotated[VillasConfig, Field(description="JSON string that conforms to VILLAS node configuration")],
        output_mime_type: Optional[str],
    ) -> str:
        """This endpoint takes the VILLAS configuration as a JSON string and converts it to an RDF reprsentation. In contrast to the /semantify-file endpoint it performs pydantic based schema validation against the official VILLAS node configuration schema. Otherwise the endpoints behaves the same as /semantify-file."""
        ...


    async def jsonld_context(
        self,
    ) -> str:
        """This endpoint provides the JSON LD context needed when working with the JSON LD output of this API."""
        ...
