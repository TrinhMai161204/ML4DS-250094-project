import streamlit as st
import matplotlib.pyplot as plt
from pages.database import search_records


def show_chart(fig):
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def visualization_show():
    st.header("Step 3. Data Visualization")

    try:
        df = search_records()
    except Exception:
        st.warning("Please insert the dataset in Step 2 first.")
        return

    if df.empty:
        st.warning("The database is empty.")
        return

    st.success(f"Loaded {len(df)} records from PostgreSQL.")

    col1, col2 = st.columns(2)

    # 1. Histogram
    with col1:
        fig, ax = plt.subplots()
        ax.hist(df["training_hours"], bins=20)
        ax.set_title("Training Hours Distribution")
        ax.set_xlabel("Training Hours")
        ax.set_ylabel("Frequency")
        show_chart(fig)

    # 2. Bar chart
    with col2:
        fig, ax = plt.subplots()
        df["education_level"].value_counts().plot(
            kind="bar", ax=ax
        )
        ax.set_title("Education Levels")
        ax.set_xlabel("Education Level")
        ax.set_ylabel("Number of Candidates")
        show_chart(fig)

    # 3. Scatter plot
    with col1:
        fig, ax = plt.subplots()
        ax.scatter(
            df["city_development_index"],
            df["training_hours"],
            alpha=0.4
        )
        ax.set_title("City Development vs Training Hours")
        ax.set_xlabel("City Development Index")
        ax.set_ylabel("Training Hours")
        show_chart(fig)

    # 4. Box plot
    with col2:
        fig, ax = plt.subplots()
        df.boxplot(
            column="training_hours",
            by="target",
            ax=ax
        )
        fig.suptitle("")
        ax.set_title("Training Hours by Job Change Status")
        ax.set_xlabel("Target (0 = No, 1 = Yes)")
        ax.set_ylabel("Training Hours")
        show_chart(fig)

    # 5. Pie chart
    with col1:
        fig, ax = plt.subplots()
        counts = df["target"].map({
            0: "Not looking",
            1: "Looking for job change"
        }).value_counts()

        ax.pie(
            counts,
            labels=counts.index,
            autopct="%1.1f%%"
        )
        ax.set_title("Job Change Distribution")
        show_chart(fig)

    # 6. Correlation heatmap
    with col2:
        fig, ax = plt.subplots()

        corr = df[[
            "city_development_index",
            "training_hours",
            "target"
        ]].corr()

        im = ax.imshow(
            corr, cmap="coolwarm", vmin=-1, vmax=1
        )

        ax.set_xticks(range(len(corr.columns)))
        ax.set_yticks(range(len(corr.columns)))
        ax.set_xticklabels(corr.columns, rotation=45)
        ax.set_yticklabels(corr.columns)

        for i in range(len(corr)):
            for j in range(len(corr)):
                ax.text(j, i, f"{corr.iloc[i, j]:.2f}",
                        ha="center", va="center")

        fig.colorbar(im)
        ax.set_title("Correlation Heatmap")
        show_chart(fig)

    # 7. Line plot
    with col1:
        fig, ax = plt.subplots()

        experience = df["experience"].replace({
            "<1": "0",
            ">20": "21"
        }).astype(int)

        rates = df.groupby(experience)["target"].mean()

        ax.plot(rates.index, rates.values, marker="o")
        ax.set_title("Job Change Rate by Experience")
        ax.set_xlabel("Years of Experience (21 = >20)")
        ax.set_ylabel("Average Job Change Rate")
        show_chart(fig)

    # 8. Violin plot
    with col2:
        fig, ax = plt.subplots()

        ax.violinplot([
            df[df["target"] == 0]["city_development_index"],
            df[df["target"] == 1]["city_development_index"]
        ], showmeans=True)

        ax.set_xticks(
            [1, 2], ["Not looking", "Looking"]
        )
        ax.set_title("City Development by Job Change Status")
        ax.set_ylabel("City Development Index")
        show_chart(fig)