import streamlit as st

# -----------------------------
# 1. Simulated Offline Learning
# -----------------------------
def build_knowledge_graph():
    # Simulating LLM extraction from documents
    return {
        "Conveyor A": {
            "type": "machine",
            "connected_to": "PLC-1",
            "function": "Transfers items from Station 1 to Station 2",
            "common_issue": "Belt misalignment"
        },
        "PLC-1": {
            "type": "plc",
            "controls": ["Conveyor A"]
        }
    }

# -----------------------------
# 2. Simulated Online Learning
# -----------------------------
def enrich_with_live_data(graph):
    live_data = {
        "Conveyor A": {
            "status": "Running",
            "temperature": "75°C"
        }
    }

    for machine, data in live_data.items():
        if machine in graph:
            graph[machine].update(data)

    return graph

# -----------------------------
# 3. Simple QA Engine
# -----------------------------
def answer_question(graph, question):
    question = question.lower()

    if "plc" in question and "conveyor a" in question:
        return graph["Conveyor A"].get("connected_to", "Not found")

    elif "issue" in question:
        return graph["Conveyor A"].get("common_issue", "Not found")

    elif "status" in question:
        return graph["Conveyor A"].get("status", "No live data")

    elif "temperature" in question:
        return graph["Conveyor A"].get("temperature", "No data")

    else:
        return "I don't know yet. This could be a knowledge gap."

# -----------------------------
# 4. Assisted Learning
# -----------------------------
def detect_knowledge_gap(graph):
    gaps = []

    if "maintenance_schedule" not in graph["Conveyor A"]:
        gaps.append("What is the maintenance schedule for Conveyor A?")

    return gaps


# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🏭 Mini Factory Brain (POC)")

# Step 1: Build graph
if "graph" not in st.session_state:
    st.session_state.graph = build_knowledge_graph()

# Step 2: Enrich with live data
st.session_state.graph = enrich_with_live_data(st.session_state.graph)

st.subheader("📊 Knowledge Graph")
st.json(st.session_state.graph)

# -----------------------------
# Q&A Section
# -----------------------------
st.subheader("💬 Ask Questions")

question = st.text_input("Ask about the factory...")

if st.button("Get Answer"):
    answer = answer_question(st.session_state.graph, question)
    st.success(answer)

# -----------------------------
# Assisted Learning Section
# -----------------------------
st.subheader("🧩 Assisted Learning (Knowledge Gaps)")

gaps = detect_knowledge_gap(st.session_state.graph)

if gaps:
    for gap in gaps:
        st.warning(gap)
        user_input = st.text_input(f"Provide answer for: {gap}")

        if user_input:
            st.session_state.graph["Conveyor A"]["maintenance_schedule"] = user_input
            st.success("Knowledge updated!")

else:
    st.success("No knowledge gaps detected!")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown(
    "This POC demonstrates: Offline learning → Online enrichment → Assisted learning → QA over factory knowledge"
)