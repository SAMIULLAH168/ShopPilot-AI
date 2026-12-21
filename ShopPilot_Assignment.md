Scorvix Solutions | OpenAI Agent SDK + FastAPI Project Page 1
Student Project for FastAPI, Databases and OpenAI Agent SDK

ShopPilot AI: E-commerce Agent Platform

Project Description

In this project, you will build a single-vendor e-commerce platform for an online store. 

Customers will be able to browse products, add items to a cart, place orders and ask an AI shopping assistant for help. 

The store owner will use an admin dashboard to manage products, orders and stock, and will also be able to ask an AI business assistant questions about the store.

You will develop the backend APIs, database design and AI agents. You do not need to build the frontend manually. 

After your backend APIs are working, you will use the AI frontend prompt in this document to generate the customer website and admin dashboard. You must connect the generated frontend to your own APIs and test it.

This is a beginner-friendly project. Complete the required levels in order. 

Do not start the AI agents before the
basic e-commerce APIs and database are working.

What You Will Practice

• Building REST APIs with FastAPI and testing them in Swagger UI.
• Designing and using PostgreSQL tables for users, products, orders and order items.
• Using MongoDB to store AI conversations and agent activity logs.
• Validating request data with Pydantic and handling errors with correct HTTP status codes.
• Creating function tools that allow agents to read or update real application data safely.
• Building a multi-agent workflow using the OpenAI Agent SDK.
• Using sessions, conversation history, handoffs and structured responses.
• Connecting an AI-generated frontend to your backend APIs.

Technical Stack

Area Technology
Language Python 3
Backend FastAPI + Uvicorn
AI framework OpenAI Agent SDK
SQL database PostgreSQL
NoSQL database MongoDB
ORM / validation SQLAlchemy + Pydantic
Testing Swagger UI at http://127.0.0.1:8000/docs
Frontend React + Tailwind CSS (generated with Claude or another AI tool)
Scorvix Solutions | OpenAI Agent SDK + FastAPI Project Page 2 Project scope Build a single-vendor store, not an Amazon-style marketplace. Use Cash on Delivery (COD) or a simulated payment status for this learning project. Do not collect or store real card details.

Suggested Project Structure

You may adjust the structure if your instructor has taught a different approach. Keep related code in separate modules so the project remains easy to understand.

shoppilot-ai/
|
|-- app/
| |-- main.py # Create FastAPI app and include routers
| |-- database/
| | |-- postgres.py # PostgreSQL connection/session
| | |-- mongo.py # MongoDB connection
| |
| |-- models/ # SQLAlchemy database models
| | |-- user.py
| | |-- product.py
| | |-- order.py
| | |-- order_item.py
| |
| |-- schemas/ # Pydantic request/response schemas
| | |-- product.py
| | |-- order.py
| | |-- user.py
| |
| |-- routes/ # Normal REST API endpoints
| | |-- products.py
| | |-- cart.py
| | |-- orders.py
| | |-- admin.py
| | |-- auth.py
| |
| |-- agents/
| | |-- orchestrator.py # Main agent
| | |-- shopping_agent.py
| | |-- support_agent.py
| | |-- inventory_agent.py
| | |-- business_agent.py
| | |-- tools.py # Function tools used by agents
| | |-- instructions.py # Agent instructions
| |
| |-- services/
| | |-- product_service.py
| | |-- order_service.py
| |
| |-- config.py # Read environment variables
| |-- dependencies.py # Shared dependencies (if needed)
|
|-- frontend/ # AI-generated React frontend
|-- .env # Secrets and database URLs

of 13
−

+