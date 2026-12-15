# Talking Data: Comparing Favorites (Data Science Project)

Demo ---> (https://colab.research.google.com/drive/1hC1L7ePIYZKbmzkK488IU9vGm17gg5pI?usp=sharing)

<img width="621" height="536" alt="Screenshot2026-12-027 01 07PM" src="https://github.com/user-attachments/assets/60206abb-aaef-4f8e-b62b-7aa88914f000" />

**Demo (.zip):** https://github.com

### How to Run the Demo
1. Download and unzip the project using the **Demo** link above.
2. Open a terminal inside the unzipped `Talking-Data-main` folder.
3. Install the required libraries and run the script:
   ```bash
   pip install -r requirements.txt
   python main.py
   ```

### Overview
In this Python data science project, I analyzed a real-world Rotten Tomatoes movie dataset using **pandas** and **matplotlib** to see how my favorite movie stacks up against other films in its genre. By filtering data, calculating summary statistics, and plotting distributions and correlations, I uncovered insights about critic ratings, audience scores, and release trends.

### How to Run the Demo
- **Google Colab (no setup required):** Click the **Open In Colab** badge above, then select **Runtime → Run all**. (Make sure `rotten_tomatoes_movies.csv` is uploaded to the Colab session files or set via its GitHub raw URL in the first code cell.)
- **Locally with Python:** Install `pandas` and `matplotlib`, then run `python main_2.py` in the project directory containing `rotten_tomatoes_movies.csv`.

### Project Requirements & Features
This project includes:
- Storing and printing the dataset row for my favorite movie using a variable.
- Filtering the full dataset to a specific movie genre using `.loc` and saving it to a new DataFrame.
- Calculating the **minimum**, **maximum**, **mean**, and **median** of a key rating column for that genre.
- Programmatically comparing my favorite movie's rating against the genre's summary statistics.
- Generating a **histogram** to visualize rating distributions with a printed analysis of the shape and spread.
- Generating a **scatter plot** to explore the relationship between two variables (such as `critic_rating` vs. `audience_rating`) with a printed takeaway.

### Extensions
- **Highlighting My Favorite Movie:** Plotted a distinct marker/point for my favorite movie directly onto the visualizations so it stands out against the rest of the genre.
- **Deeper Data Exploration & Custom Styling:** *(Optional: Add any extra charts, custom colors, or trends you explored here!)*

### Dataset & Attributions
- **Girls Who Code** Data Science Starter Code.
- **Dataset (`rotten_tomatoes_movies.csv`):** Originally scraped from Rotten Tomatoes by Stefano Leone and available on [Kaggle (CC0: Public Domain)](https://www.kaggle.com/datasets/stefanoleone992/rotten-tomatoes-movies-and-critic-reviews-dataset?select=rotten_tomatoes_movies.csv). Modified for student usability by extracting `year_released` from `original_release_date`, dropping `NA` values, and selecting `movie_title`, `year_released`, `critic_rating`, `audience_rating`, and `genres`.
