from dotenv import load_dotenv
import os

from autogen import ConversableAgent


# =====================================
# LOAD ENVIRONMENT VARIABLES
# =====================================
load_dotenv()


# =====================================
# OPENAI MODEL CONFIGURATION
# =====================================
llm_config = {
    "model": "gpt-4o-mini",
    "api_key": os.getenv("OPENAI_API_KEY")
}


# =====================================
# CREATE AGENTS
# =====================================
def create_agents():

    # -------------------------
    # Agent 1
    # Personal information
    # -------------------------
    onboarding_personal_information_agent = ConversableAgent(
        name="personal_information_agent",

        system_message="""
You are a helpful customer onboarding agent.

Your job is to gather:
- customer name
- customer location

Do not ask for any other information.

When you have gathered everything,
reply only with:

TERMINATE
""",

        llm_config=llm_config,

        code_execution_config=False,

        human_input_mode="NEVER",
    )

    # -------------------------
    # Agent 2
    # Topic preference
    # -------------------------
    onboarding_topic_preference_agent = ConversableAgent(
        name="topic_preference_agent",

        system_message="""
You are a helpful customer onboarding agent.

Your job is to gather
customer preferences on news topics.

Do not ask for any other information.

When you have gathered everything,
reply only with:

TERMINATE
""",

        llm_config=llm_config,

        code_execution_config=False,

        human_input_mode="NEVER",
    )

    # -------------------------
    # Agent 3
    # Engagement
    # -------------------------
    customer_engagement_agent = ConversableAgent(
        name="customer_engagement_agent",

        system_message="""
You are a helpful customer service agent.

You should provide something fun
for the customer based on:

- personal information
- topic preferences

This can include:
- fun facts
- jokes
- interesting stories

Make it engaging and fun.

When finished,
reply with TERMINATE.
""",

        llm_config=llm_config,

        code_execution_config=False,

        human_input_mode="NEVER",

        is_termination_msg=lambda msg:
            "terminate" in msg.get(
                "content",
                ""
            ).lower(),
    )

    return (
        onboarding_personal_information_agent,
        onboarding_topic_preference_agent,
        customer_engagement_agent
    )


# =====================================
# STEP 1
# PERSONAL INFORMATION
# =====================================
def run_personal_information_step(
    user_message
):

    (
        personal_agent,
        _,
        _
    ) = create_agents()

    result = personal_agent.generate_reply(
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    return result


# =====================================
# STEP 2
# TOPIC PREFERENCES
# =====================================
def run_topic_preferences_step(
    user_message
):

    (
        _,
        topic_agent,
        _
    ) = create_agents()

    result = topic_agent.generate_reply(
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    return result


# =====================================
# STEP 3
# CUSTOMER ENGAGEMENT
# =====================================
def run_customer_engagement_step(
    name,
    location,
    topics
):

    (
        _,
        _,
        engagement_agent
    ) = create_agents()

    prompt = f"""
Customer information:

Name:
{name}

Location:
{location}

Topics:
{topics}

Please create
an engaging response.
"""

    result = engagement_agent.generate_reply(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return result