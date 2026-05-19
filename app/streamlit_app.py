import streamlit as st

from agents import (
    run_personal_information_step,
    run_topic_preferences_step,
    run_customer_engagement_step
)


# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="AI Agent Playground — Customer Onboarding",
    layout="wide"
)


# =====================================
# SESSION STATE
# =====================================
if "step" not in st.session_state:
    st.session_state.step = 1

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "name" not in st.session_state:
    st.session_state.name = ""

if "location" not in st.session_state:
    st.session_state.location = ""

if "topics" not in st.session_state:
    st.session_state.topics = ""

if "completed" not in st.session_state:
    st.session_state.completed = False

if "waiting_for_location" not in st.session_state:
    st.session_state.waiting_for_location = False

if "name_location" not in st.session_state:
    st.session_state.name_location = ""


# =====================================
# HEADER
# =====================================
st.title(
    "AI Agent Playground"
)

st.caption(
    "Sequential customer onboarding using AutoGen and OpenAI"
)

st.divider()

left, right = st.columns([2, 1])


# =====================================
# LEFT SIDE — CHAT
# =====================================
with left:

    st.subheader(
        "Customer Onboarding"
    )

    # -----------------------------
    # Initial message
    # -----------------------------
    if len(
        st.session_state.chat_history
    ) == 0:

        first_message = (
            "Hello! I'm here to help "
            "you get started with our "
            "product.\n\n"
            "Could you tell me your "
            "name and location?"
        )

        st.session_state.chat_history.append(
            {
                "role": "agent",
                "content": first_message
            }
        )

    # -----------------------------
    # Render history
    # -----------------------------
    for msg in (
        st.session_state.chat_history
    ):

        speaker = (
            "Assistant"
            if msg["role"] == "agent"
            else "You"
        )

        st.markdown(
            f"**{speaker}:** "
            f"{msg['content']}"
        )

    # -----------------------------
    # Chat input
    # -----------------------------
    if not st.session_state.completed:

        user_input = st.chat_input(
            "Type your answer..."
        )

        if user_input:

            # Add user message
            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )

            # =================================
            # STEP 1
            # PERSONAL INFORMATION
            # =================================
            if st.session_state.step == 1:

                response = (
                    run_personal_information_step(
                        user_input
                    )
                )

                # -------------------------
                # CASE 1
                # We already have the name
                # Now expecting location
                # -------------------------
                if (
                    st.session_state
                    .waiting_for_location
                ):

                    st.session_state.location = (
                        user_input.strip()
                    )

                    st.session_state.name_location = (
                        f"{st.session_state.name}, "
                        f"{st.session_state.location}"
                    )

                    st.session_state.chat_history.append(
                        {
                            "role": "agent",
                            "content":
                            (
                                "Great!\n\n"
                                "What topics are "
                                "you interested in "
                                "reading about?"
                            )
                        }
                    )

                    st.session_state.waiting_for_location = False
                    st.session_state.step = 2

                    st.rerun()

                # -------------------------
                # CASE 2
                # User gave:
                # "name, location"
                # -------------------------
                parts = user_input.split(",")

                if len(parts) >= 2:

                    st.session_state.name = (
                        parts[0].strip()
                    )

                    st.session_state.location = (
                        parts[1].strip()
                    )

                    st.session_state.name_location = (
                        user_input
                    )

                    st.session_state.chat_history.append(
                        {
                            "role": "agent",
                            "content":
                            (
                                "Great!\n\n"
                                "What topics are "
                                "you interested in "
                                "reading about?"
                            )
                        }
                    )

                    st.session_state.step = 2

                    st.rerun()

                # -------------------------
                # CASE 3
                # Only name provided
                # -------------------------
                else:

                    st.session_state.name = (
                        user_input.strip()
                    )

                    st.session_state.waiting_for_location = True

                    st.session_state.chat_history.append(
                        {
                            "role": "agent",
                            "content":
                            (
                                f"Nice to meet you, "
                                f"{st.session_state.name}!\n\n"
                                "What city or country "
                                "are you based in?"
                            )
                        }
                    )

                    st.rerun()

            # =================================
            # STEP 2
            # TOPIC PREFERENCES
            # =================================
            elif st.session_state.step == 2:

                st.session_state.topics = (
                    user_input
                )

                response = (
                    run_topic_preferences_step(
                        user_input
                    )
                )

                engagement = (
                    run_customer_engagement_step(
                        name=(
                            st.session_state
                            .name
                        ),
                        location=(
                            st.session_state
                            .location
                        ),
                        topics=(
                            st.session_state
                            .topics
                        )
                    )
                )

                st.session_state.chat_history.append(
                    {
                        "role": "agent",
                        "content":
                        str(engagement)
                    }
                )

                st.session_state.step = 3
                st.session_state.completed = True

                st.rerun()


# =====================================
# RIGHT SIDE
# =====================================
with right:

    st.subheader(
        "Workflow Progress"
    )

    step_1 = (
        "✅"
        if st.session_state.step > 1
        else "⬜"
    )

    step_2 = (
        "✅"
        if st.session_state.step > 2
        else "⬜"
    )

    step_3 = (
        "✅"
        if st.session_state.completed
        else "⬜"
    )

    st.markdown(
        f"""
{step_1} Personal Information

{step_2} Topic Preferences

{step_3} Customer Engagement
"""
    )

    st.divider()

    st.subheader(
        "Collected Profile"
    )

    st.write(
        "Name:",
        st.session_state.name
    )

    st.write(
        "Location:",
        st.session_state.location
    )

    st.write(
        "Topics:",
        st.session_state.topics
    )

    st.divider()

    st.markdown("""
### What this demonstrates

- Sequential agent workflows  
- Customer onboarding automation  
- Context passing between agents  
- Personalized engagement  
- Multi-agent orchestration  
""")

    # -----------------------------
    # Restart
    # -----------------------------
    if st.button(
        "Restart Conversation"
    ):

        for key in list(
            st.session_state.keys()
        ):
            del st.session_state[key]

        st.rerun()