import streamlit as st
from agent import CompetitiveAgent


st.set_page_config(
    page_title="AI Competitive Intelligence",
    page_icon="🤖",
    layout="wide"
)


st.title("🤖 AI Competitive Intelligence Agent")

st.write(
    "Monitor companies, research, competitors and industry news."
)


topic = st.text_input(
    "Enter company or topic",
    placeholder="Example: NVIDIA AI"
)


if st.button("🚀 Start Analysis"):

    if topic == "":
        st.warning("Please enter a company or topic.")

    else:

        agent = CompetitiveAgent()

        with st.spinner("🤖 Agent is working..."):

            results = agent.run(topic)

        st.success("✅ Analysis completed!")

        st.subheader("🧠 Agent Observations")

        if results:

            for result in results:
                st.write("🔹", result)

        else:

            st.write("No results found.")