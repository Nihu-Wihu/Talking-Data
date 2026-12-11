# Talking Data: Comparing Favorites (Data Science Project)

Demo-->

![Screenshot of the Talking Data visualizations](screenshot.png)

### Overview
In this Python data science project, I analyzed a real-world Rotten Tomatoes movie dataset using **pandas** and **matplotlib** to see how my favorite movie stacks up against other films in its genre. By filtering data, calculating summary statistics, and plotting distributions and correlations, I uncovered insights about critic ratings, audience scores, and release trends.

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