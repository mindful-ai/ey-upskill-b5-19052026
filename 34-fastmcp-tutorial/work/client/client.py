import asyncio

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


async def main():

    transport = PythonStdioTransport(
        script_path=r"E:\Lenovo Ideapad 330\company-material\digital-workforce-transformation\ai-upskill-5\34-fastmcp-tutorial\work\server\server.py",
        python_cmd="python"
    )

    client = Client(transport)

    async with client:

        tools = await client.list_tools()

        print("\nAVAILABLE TOOLS:")

        for tool in tools:
            print(tool.name)

        # List employees
        result = await client.call_tool(
            "list_employees",
            {}
        )

        print("\nEMPLOYEES:")
        print(result)

        # Add employee
        result = await client.call_tool(
            "add_employee",
            {
                "name": "David",
                "department": "AI",
                "salary": 120000
            }
        )

        print("\nADD RESULT:")
        print(result)

        # Get employee
        result = await client.call_tool(
            "get_employee",
            {
                "emp_id": 1
            }
        )

        print("\nEMPLOYEE DETAILS:")
        print(result)


asyncio.run(main())