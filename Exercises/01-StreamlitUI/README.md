# Exercise 1: Streamlit User Interface

**INFO 4000 · Swapnil Roy**

![Streamlit UI app after a completed run, showing input controls, a personalized greeting, a random line chart, and an uploaded image preview.](Demo.jpg)

*Application preview: the Summary tab after clicking Run.*

## Table of Contents

1. [Introduction](#1-introduction)
2. [Learning Objectives](#2-learning-objectives)
3. [Exercise Requirements](#3-exercise-requirements)
4. [Required Setup](#4-required-setup)
5. [Running the Application](#5-running-the-application)
6. [Checking the Application](#6-checking-the-application)
7. [Implementation Notes](#7-implementation-notes)
8. [Layout Explanation](#8-layout-explanation)
9. [References](#9-references)

## 1. Introduction

This exercise uses Streamlit to build a small interface with separate input and
output areas. Enter a name, choose how many random points to generate, and
optionally upload an image. Clicking **Run** produces a line chart and displays
the results in a tabbed output area.

The focus is on arranging an interface with columns, containers, tabs, and an
expander. The generated values are sample data for practicing these components.

## 2. Learning Objectives

After completing this exercise, you should be able to:

- Arrange input widgets and results in separate columns.
- Reserve an output area with a container and populate it after a button click.
- Organize related output with tabs.
- Place instructions inside an expander.
- Collect text, numeric input, and an optional uploaded image.
- Preserve completed results across widget interactions using session state.

## 3. Exercise Requirements

The professor's exercise specifies the following interface:

- A wide page layout with a title and short caption.
- Two columns: **Inputs** on the left and **Outputs** on the right.
- Inputs for a name, a number **N**, an optional image upload, and a **Run** button.
- A results container on the right containing:
  - A greeting when the user provides a name.
  - A simple chart with **N** random points.
  - A preview of the uploaded image, when provided.
- An **Instructions** expander on the left.
- Tabs on the right, such as **Summary** and **Details**.

The original submission calls for one Python file and a short note of three to
five sentences explaining where and why columns, a container, tabs, and an
expander were used. This implementation is in [app.py](app.py); the explanation
appears in [Section 8](#8-layout-explanation).

## 4. Required Setup

This project uses Python 3.12 or later and [uv](https://docs.astral.sh/uv/) to
manage its environment. Its dependencies are Streamlit, NumPy, and pandas.
The `.python-version` file selects Python 3.12 for local development.

From the repository root, enter this exercise directory and install the locked
dependencies:

```bash
cd Exercises/01-StreamlitUI
uv sync --locked
```

Run the remaining commands from this directory. It has its own `pyproject.toml`,
`uv.lock`, and virtual environment, separate from the repository's root project.

## 5. Running the Application

Start the Streamlit development server:

```bash
uv run streamlit run app.py
```

Open the local URL printed in your terminal. Streamlit normally uses
`http://localhost:8501`, but may choose another port if that port is occupied.

1. Enter your name, or leave it blank.
2. Set **Points** to a value from **1** through **100**.
3. Optionally upload a PNG, JPG, JPEG, or GIF image.
4. Click **Run**.
5. Examine the **Summary** and **Details** tabs.

**Summary** contains the greeting, chart, and optional image preview. **Details**
contains the same generated data as a table, along with its point count, mean,
sample standard deviation, and uploaded filename.

> **Note:** Changing an input does not replace the displayed results. Click
> **Run** again to generate new data and apply the current name and image.

Press **Ctrl+C** in the terminal to stop the server.

## 6. Checking the Application

Try the following cases to check the interface and its behavior:

| Action | Expected result |
| --- | --- |
| Open the app before clicking Run | Both tabs explain how to get started. |
| Enter a name and generate 10 points | Summary shows a greeting; Details contains 10 rows. |
| Leave the name blank and click Run | The chart still appears without a personalized greeting. |
| Upload a supported image and click Run | Summary shows the preview; Details shows the filename. |
| Change an input after a completed run | The previous results remain visible. |
| Click Run again | The output updates to reflect the current inputs and newly generated data. |
| Generate exactly one point | Standard deviation displays `N/A` with an explanation. |

Each click generates a fresh random sample, so the values and summary statistics
will generally change even when the point count stays the same.

## 7. Implementation Notes

The left column receives one share of the available width and the right receives
two. The output container holds both tabs, keeping the chart and detailed results
together.

When **Run** is clicked, the app saves a snapshot in
`st.session_state["completed_run"]`. This snapshot includes the name, image bytes,
filename, and generated DataFrame. Subsequent widget interactions display that
snapshot until another run replaces it. These results are kept in the current
Streamlit session; they are not saved to a file.

Beyond the professor's base requirements, this version adds a full data table,
summary statistics, persistent results, and a bordered output container. For a
single point, it reports that sample standard deviation requires at least two
observations rather than displaying `nan`.

## 8. Layout Explanation

I used columns to separate the input controls on the left from the results on
the right, giving the output column more space for the chart and image. I used
a bordered container to group the generated results in one output area. The
Summary and Details tabs separate the greeting, chart, and image preview from
the underlying data and statistics. I placed the instructions in an expander so
users can read them when needed and collapse them afterward.

## 9. References

- **Assignment:** Professor's *Exercise 1* slides and accompanying
  `Exercise1_Solution.py`, provided with the Week 1 course materials.
- **Documentation:** [Streamlit](https://docs.streamlit.io/),
  [NumPy](https://numpy.org/doc/), [pandas](https://pandas.pydata.org/docs/), and
  [uv](https://docs.astral.sh/uv/).
- **Presentation style:** Inspired by the numbered sections and instructional
  organization of UGA's [CS 1302 Unix: Getting Started tutorial](https://github.com/cs1302uga/cs1302-tutorials/blob/master/unix/unix-getting-started.rst).
