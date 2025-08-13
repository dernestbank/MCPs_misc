# MCP Server 1

This is a FastAPI-based server that provides a simple API for web searches.

## Installation

To install the server, run the following command:
```
pip install -r requirements.txt
```
## Usage

To start the server, run the following command:
```
python server.py
```
The server will be available at `http://127.0.0.1:8000`.

## API Endpoints

The server provides the following API endpoints:

* `/web_search`: Performs a web search using the Tavily API.
	+ Parameters:
		- `query`: The search query.
	+ Returns:
		- A list of search results.

## Tools

The server provides the following tools:

* `web_search`: Performs a web search using the Tavily API.
	+ Parameters:
		- `query`: The search query.
	+ Returns:
		- A list of search results.
