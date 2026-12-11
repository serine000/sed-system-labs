## Project 01: Simple Model API Deployment
This project builds an API application to send and receive requests to a model endpoint that classifies images.

## Components
- The schemas defining the request/response contracts.
- The actual API router that defines the methods and functionalities triggered.
- The docker files (docker-compose and Dockerfile) that define the application and its resources for packaging.
- The model loader loads and sets up the model at start time for quick usage on inference.
- A config file to define the configuration variables needed and read from the .env file.

### Docker image
For the image, the python base will be python 3.12 with a debian 13 (slim-trixie) base.
The pinned image is python:3.12-slim-trixie along with the digest to ensure reproducible builds.
