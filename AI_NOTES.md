# AI Usage Notes

## AI-generated Assistance

I used ChatGPT as a development assistant during this assignment. AI was primarily used to:

- Generate the initial FastAPI project structure.
- Suggest implementations for the API endpoints.
- Generate boilerplate for the Pydantic models.
- Suggest the JSON storage layer structure.
- Help create the initial pytest test cases.
- Improve API documentation and Swagger metadata.

## What I Implemented and Modified

I reviewed and integrated the AI suggestions into the project. During development I:

- Organized the project structure.
- Verified all API endpoints using Swagger UI.
- Tested all functionality using pytest.
- Adjusted the routing and storage logic to work correctly with JSON persistence.
- Improved the API documentation by adding response models, endpoint summaries, and tags.
- Added type hints and documentation comments to improve code readability.

## Validation Performed

To verify correctness, I:

- Tested every endpoint manually using Swagger UI.
- Verified JSON data persistence.
- Confirmed filtering, summary calculation, and deletion behavior.
- Ran the complete pytest suite until all tests passed successfully.

## AI Suggestions Not Used

Some AI suggestions were intentionally not implemented.

- Using SQLite instead of JSON storage.
- Introducing a service layer and repository pattern.
- Adding authentication and user management.
- Containerizing the application with Docker.

These ideas would improve a production application but were outside the scope of the assignment. I chose to keep the implementation aligned with the stated requirements while maintaining clean, readable code.
