import json
from typing import Annotated, Union, Optional

from fastapi import Response, HTTPException
from openapi_core.validation.request.exceptions import InvalidRequestBody
from pydantic import StrictBytes, StrictStr, Field

from vsc import get_semantic_representation, json_ld_context
from vsc_api.apis.semantics_api_base import BaseSemanticsApi
from vsc_api.models.villas_config import VillasConfig


class SemanticsApi(BaseSemanticsApi):
    async def semantify_file(
            self,
            body: Annotated[Union[StrictBytes, StrictStr, tuple[StrictStr, StrictBytes]], Field(description="The binary string containing the JSON file")],
            output_mime_type: Optional[str],
    ) -> bytes:
        """This endpoint takes an octet-stream and attempts to parse JSON from it and then attempts the conversion to RDF. The result is an octet-stream that includes the RDF version. Serialization format can be decided via query parameters."""
        if output_mime_type is None:
            output_mime_type = 'text/turtle'
        try:
            output = get_semantic_representation(body, output_mime_type)
        except InvalidRequestBody as e:
            raise HTTPException(status_code=400, detail=f"JSON Schema validation failed:\n{e.details['message']}")
        if output is None:
            raise HTTPException(status_code=400, detail="unsupported target mime type")
        return Response(output, media_type=output_mime_type)

    async def semantify_json(
            self,
            villas_config: Annotated[
                VillasConfig, Field(description="JSON string that conforms to VILLAS node configuration")],
            output_mime_type: Optional[str],
    ) -> str:
        """This endpoint takes the VILLAS configuration as a JSON string and converts it to an RDF reprsentation. In contrast to the /semantify-file endpoint it performs pydantic based schema validation against the official VILLAS node configuration schema. Otherwise the endpoints behaves the same as /semantify-file."""
        if output_mime_type is None:
            output_mime_type = 'text/turtle'
        output = get_semantic_representation(villas_config.model_dump_json(by_alias=True), output_mime_type)
        return Response(output, media_type=output_mime_type)

    async def jsonld_context(
            self,
    ) -> str:
        """This endpoint provides the JSON LD context needed when working with the JSON LD output of this API."""
        return json_ld_context
