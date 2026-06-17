from collections import defaultdict

import pandas as pd
import streamlit as st
from sqlalchemy import desc

from app.db import Base, SessionLocal, engine
from app.models import (
    LogMetric,
    DocumentChunk,
    User,
    Chat,
    Message
)

st.set_page_config(
    page_title="RAG Resume Dashboard",
    layout="wide"
)

st.title("AI Resume Screening Dashboard")
st.caption("Analytics Dashboard for Resume Screening Assistant")

Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    metrics = (
        db.query(LogMetric)
        .order_by(
            desc(LogMetric.created_at),
            LogMetric.id
        )
        .all()
    )

    document_chunks = (
        db.query(DocumentChunk)
        .all()
    )

    total_chunks = (
        db.query(DocumentChunk)
        .count()
    )

    total_resumes = (
        db.query(DocumentChunk.source)
        .distinct()
        .count()
    )

    total_users = (
        db.query(User)
        .count()
    )

    total_chats = (
        db.query(Chat)
        .count()
    )

    total_messages = (
        db.query(Message)
        .count()
    )

finally:
    db.close()

st.subheader("System Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Resumes", total_resumes)
col2.metric("Document Chunks", total_chunks)
col3.metric("Users", total_users)
col4.metric("Chats", total_chats)
col5.metric("Messages", total_messages)

st.divider()

st.subheader("Resume Sources")

source_counts = defaultdict(int)

for chunk in document_chunks:
    source_counts[chunk.source] += 1

source_df = pd.DataFrame(
    {
        "Resume": list(source_counts.keys()),
        "Chunks": list(source_counts.values())
    }
)

if not source_df.empty:
    st.bar_chart(
        source_df.set_index("Resume")
    )
else:
    st.warning("No resume data available.")
from collections import defaultdict

import pandas as pd
import streamlit as st
from sqlalchemy import desc

from app.db import Base, SessionLocal, engine
from app.models import (
    LogMetric,
    DocumentChunk,
    User,
    Chat,
    Message
)

st.set_page_config(
    page_title="RAG Resume Dashboard",
    layout="wide"
)

st.title("AI Resume Screening Dashboard")
st.caption("Analytics Dashboard for Resume Screening Assistant")

Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    metrics = (
        db.query(LogMetric)
        .order_by(
            desc(LogMetric.created_at),
            LogMetric.id
        )
        .all()
    )

    document_chunks = (
        db.query(DocumentChunk)
        .all()
    )

    total_chunks = (
        db.query(DocumentChunk)
        .count()
    )

    total_resumes = (
        db.query(DocumentChunk.source)
        .distinct()
        .count()
    )

    total_users = (
        db.query(User)
        .count()
    )

    total_chats = (
        db.query(Chat)
        .count()
    )

    total_messages = (
        db.query(Message)
        .count()
    )

finally:
    db.close()

st.subheader("System Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Resumes", total_resumes)
col2.metric("Document Chunks", total_chunks)
col3.metric("Users", total_users)
col4.metric("Chats", total_chats)
col5.metric("Messages", total_messages)

st.divider()

st.subheader("Resume Sources")

source_counts = defaultdict(int)

for chunk in document_chunks:
    source_counts[chunk.source] += 1

source_df = pd.DataFrame(
    {
        "Resume": list(source_counts.keys()),
        "Chunks": list(source_counts.values())
    }
)

if not source_df.empty:
    st.bar_chart(
        source_df.set_index("Resume")
    )
else:
    st.warning("No resume data available.")
st.divider()

# ==========================
# Candidate Search
# ==========================

st.subheader("Candidate Resume Search")

search_text = st.text_input(
    "Search by candidate name, skill, technology or keyword"
)

if search_text:

    results = []

    for chunk in document_chunks:

        if search_text.lower() in chunk.chunk_text.lower():

            results.append(
                {
                    "Resume": chunk.source,
                    "Content Preview": chunk.chunk_text[:300]
                }
            )

    if results:

        st.success(
            f"Found {len(results)} matching records"
        )

        st.dataframe(
            pd.DataFrame(results),
            use_container_width=True
        )

    else:

        st.warning(
            "No matching resume content found."
        )

st.divider()

# ==========================
# Skills Distribution
# ==========================

st.subheader("Skills Distribution")

skills = [
    "python",
    "sql",
    "java",
    "aws",
    "azure",
    "docker",
    "tensorflow",
    "pytorch",
    "machine learning",
    "deep learning"
]

skill_counts = {}

for skill in skills:

    count = 0

    for chunk in document_chunks:

        if skill.lower() in chunk.chunk_text.lower():

            count += 1

    skill_counts[skill.upper()] = count

skill_df = pd.DataFrame(
    {
        "Skill": list(skill_counts.keys()),
        "Count": list(skill_counts.values())
    }
)

st.bar_chart(
    skill_df.set_index("Skill")
)

st.divider()

# ==========================
# Resume Data
# ==========================

st.subheader("Resume Data")

resume_rows = []

for chunk in document_chunks:

    resume_rows.append(
        {
            "Source": chunk.source,
            "Chunk Preview": chunk.chunk_text[:200]
        }
    )

if resume_rows:

    st.dataframe(
        pd.DataFrame(resume_rows),
        use_container_width=True
    )

st.divider()

# ==========================
# Existing Metrics Dashboard
# ==========================

if metrics:

    rows = []

    for metric in metrics:

        rows.append(
            {
                "metric_key": metric.metric_key,
                "metric_label": metric.metric_label,
                "metric_value": metric.metric_value,
                "unit": metric.unit,
                "category": metric.category,
                "created_at": metric.created_at,
            }
        )

    df = pd.DataFrame(rows)

    latest_by_key = (
        df.sort_values(
            by=["created_at"],
            ascending=False
        )
        .drop_duplicates(
            subset=["metric_key"]
        )
    )

    latest_by_key = (
        latest_by_key.sort_values(
            by=["category", "metric_label"]
        )
    )

    st.subheader("Application Metrics")

    categories = sorted(
        latest_by_key["category"]
        .unique()
        .tolist()
    )

    selected_category = st.selectbox(
        "Filter Category",
        options=["all"] + categories
    )

    if selected_category == "all":

        filtered = latest_by_key

    else:

        filtered = latest_by_key[
            latest_by_key["category"]
            == selected_category
        ]

    chart_df = filtered[
        ["metric_label", "metric_value"]
    ].set_index(
        "metric_label"
    )

    st.bar_chart(chart_df)

    st.subheader("All Log Metrics")

    st.dataframe(
        latest_by_key[
            [
                "metric_key",
                "metric_label",
                "metric_value",
                "unit",
                "category",
                "created_at"
            ]
        ],
        use_container_width=True
    )

    st.subheader("Metric Summary")

    summary_df = pd.DataFrame(
        [
            {
                "Name": "Total Saved Metrics",
                "Value": len(metrics)
            },
            {
                "Name": "Unique Metric Keys",
                "Value": latest_by_key[
                    "metric_key"
                ].nunique()
            }
        ]
    )

    st.table(summary_df)

else:

    st.info(
        "No log metrics found."
    )