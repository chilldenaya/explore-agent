"""Explore Agent.

Authors:
    - Denaya

References:
    - https://python.langchain.com/docs/tutorials/sql_qa/
"""

import asyncio
from pprint import pprint

from langchain.chat_models import init_chat_model
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_core.prompts import ChatPromptTemplate
from langgraph.prebuilt import create_react_agent

from prompt import SQL_AGENT_PROMPT

llm = init_chat_model("gpt-5-nano", model_provider="openai")
db = SQLDatabase.from_uri("sqlite:///expense_tracker.db")
query_prompt_template = ChatPromptTemplate(
    [("system", SQL_AGENT_PROMPT), ("user", "Question: {input}")],
)
toolkit = SQLDatabaseToolkit(db=db, llm=llm)


async def main():
    """Main function."""
    tools = toolkit.get_tools()
    pprint(f"Tools used: {tools}")
    agent_executor = create_react_agent(llm, tools, prompt=SQL_AGENT_PROMPT)

    question = "Generate a comprehensive report on the expense of Bob this month."
    for step in agent_executor.stream(
        {"messages": [{"role": "user", "content": question}]},
        stream_mode="values",
    ):
        step["messages"][-1].pretty_print()


if __name__ == "__main__":
    asyncio.run(main())
