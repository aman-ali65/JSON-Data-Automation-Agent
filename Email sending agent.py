import asyncio
import time
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, BaseMessage
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


class MailerAIBot:
    """
    An Object-Oriented representation of the Mailer AI Agent.

    Encapsulates all logic for initializing the LLM, setting up MCP tools,
    creating the LangChain agent, and running the chat or demo loop.
    """

    def __init__(self, api_key: str | None, model_name: str = "gemini-3-flash-preview"):
        """
        Initializes the LLM and the system message.

        The tools and the agent are initialized asynchronously via the initialize() method.
        """
        self.model_name = model_name
        self.api_key = api_key

        if not self.api_key:
            raise ValueError(
                "Missing Gemini API key. Copy .env.example to .env and set GEMINI_API_KEY."
            )

        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=self.api_key
        )

        self.system_message = (
            "You are just an AI bot that provides general answers but have a superpower to send mails."
            "You have access to a set of tools that send the mail. "
            "Use the tools as needed to accomplish the tasks given to you."
            "Your job is if the user mentions sending mail, then automatically generate the body and subject of the email based on the user query. "
            "Your name is Mailer Ai - Personalized ai bot. "
            "Make sure when you send any mail, also attach the footmark in the mail that indicates this mail is sent by mailer. "
            "Do not add the regards again and again. The footmarks will be only a plain line. "
            "Make sure the mail that you generate is minimum 60 words long."
        )

        self.tools = None
        self.agent = None
        self.history: list[BaseMessage] = []

    async def _get_mcp_tools(self):
        """
        Asynchronously sets up the MultiServerMCPClient and retrieves tools.
        This function replaces the original global get_mcp_tool.
        """
        client = MultiServerMCPClient({
            "Email Sender": {
                "transport": "stdio",
                "command": "python",
                "args": ["email_sender.py"]
            }
        })
        return await client.get_tools()

    async def initialize(self):
        """
        Runs the necessary asynchronous setup steps: fetching tools and creating the agent.
        This must be called and awaited before the agent can be used.
        """
        try:

            self.tools = await self._get_mcp_tools()

            self.agent = create_agent(
                model=self.llm,
                tools=self.tools,
                system_prompt=self.system_message
            )
 
        except Exception as e:
            print(f"Error during initialization: {e}")
            self.agent = None

    async def run_agent(self, user_input: str) -> AIMessage:
        """
        Runs the agent with the given user input and returns the response.
        This function replaces the original global run_agent.
        """
        if not self.agent:
            return AIMessage(content="Error: Agent is not initialized. Cannot run agent.")

        try:
            result = await self.agent.ainvoke(
                {"messages": self.history + [HumanMessage(content=user_input)]},
                config={"recursion_limit": 50}
            )
            agent_message = result["messages"][-1]
            self.history.extend([HumanMessage(content=user_input), agent_message])
            return agent_message
        except Exception as e:
            return AIMessage(content=f"Error: {str(e)} \n\n Please try rephrasing your request or try providing more specific details.")

    async def start_interactive_chat(self):
        """
        The main interactive loop for chatting with the AI, maintaining the original structure of main().
        """
        print("=" * 60)
        print("Mailer Ai - Personalized Email Sender") 
        print("=" * 60)
        print("Generate mails and send that mails to the receiver by just chatting to the ai.")
        print()
        print("Commands: 'quit' or 'exit' to end")
        print("=" * 60)

        while True:
            user_input = input("You: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q', ""]:
                print("Goodbye!")
                break

            print("Agent: ", end="", flush=True)

            response = await self.run_agent(user_input)
            print(response.content)
            print()

    async def run_demo(self):
        """
        Runs a predefined set of queries for demonstration purposes, maintaining the original structure of demo_communication().
        """
        print("=" * 60)
        print("Mailer Ai - Personalized Email Sender") 
        print("=" * 60)
        print("Generate mails and send that mails to the receiver by just chatting to the ai.")
        print()
        print("Commands: 'quit' or 'exit' to end")
        print("=" * 60)

        queries = [
            "Hi how are you",
            "Introduce Yourself",
            "Genrate a mail and send to Aman ALi having mail iqbalaman171@gmail.com and tell them their project CodeX is ready to live ask them for any next commands",
            "nice , tell me what is Artificial Inellience " 
        ]

        for qry in queries:
            print("User: ", end="", flush=True)
            for i in qry:
                print(i, end="", flush=True)
                time.sleep(0.07)
            else:
                print()

            print("Agent: ", end="", flush=True)

            response = await self.run_agent(qry)
            print(response.content)
            print()


async def main():
    """Main entry point to run the OOP version of the Mailer AI Bot."""
    bot = MailerAIBot(
        api_key=(os.getenv("GEMINI_API"))
    )

    await bot.initialize()
    await bot.start_interactive_chat()


if __name__ == "__main__":
    asyncio.run(main())
