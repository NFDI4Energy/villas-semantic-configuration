# VILLAS Semantic Conf API

This repository contains currently two Python packages and an OPENAPI specification.
It can be used to host a lightweight fastapi app that can convert VILLAS configuration files in JSON format to a
semantic web representation.
The semantic version uses the Ontology defined in NFDI4Energy task area 5 about simulation scenarios: https://github.com/NFDI4Energy/simulation-scenario-ontology

## VILLAS Semantic Configuration Package

This base package contains the functionality to perform the actual conversion if it is needed without the API.
It does also perform a schema validation against the combined openapi.yaml file included in the package.

## VSC-API Package

This is the actual fastapi implementation. It has been generated from the OPENAPI specification using the openapi code generator and the fastapi template.
It contains a Dockerfile to build a docker image of the API.

