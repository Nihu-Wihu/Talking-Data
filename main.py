#Talking Data Starter Code

#Part 2 Setting up the program
import pandas as pd
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)
pd.set_option('max_colwidth', None)

movieData = pd.read_csv('./rotten_tomatoes_movies.csv')
favMovie = "The Wild Robot"
print("My favorite movie is " + favMovie)


#Part 3 Investigate the data
#print(movieData.head())
#print(movieData["movie_title"])


#Part 4 Filter data
print("\nThe data for my favorite movie is:\n")
#Create a new variable to store your favorite movie information
favMovieBooleanList = movieData["movie_title"] == favMovie
favMovieData = movieData.loc[favMovieBooleanList]
print(favMovieData)




print("\n\n")

#Create a new variable to store a new data set with a certain genre
#Extension 2: Filtering by both Animation genre and release year after 2015
recentAnimationBooleanList = (movieData["genres"].str.contains("Animation")) & (movieData["year_released"] > 2015)
recentAnimationData = movieData.loc[recentAnimationBooleanList]

numOfMovies = recentAnimationData.shape[0]

print("We will be comparing " + favMovie +
      " to other movies under the genre Animation released after 2015 in the data set.\n")
print("There are " + str(numOfMovies) + " movies under the category Animation released after 2015.")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
input("Press enter to see more information about how " + favMovie +
      " compares to other movies in this genre.\n")

#Part 5 Describe data
#min
min = recentAnimationData["audience_rating"].min()
print("The min audience rating of the data set is: " + str(min))
print(favMovie + " is rated " + str(98 - min) + " points higher than the lowest rated movie.")
print()

#find max
max = recentAnimationData["audience_rating"].max()
print("The max audience rating of the data set is: " + str(max))
print(favMovie + " is rated " + str(max - 98) + " points lower than the highest rated movie.")
print()

#find mean
mean = recentAnimationData["audience_rating"].mean()
print("The mean audience rating of the data set is: " + str(mean))
print(favMovie + " is higher than the mean movie rating.")

#find median
median = recentAnimationData["audience_rating"].median()
print("The median audience rating of the data set is: " + str(median))
print(favMovie + " is higher than the median movie rating.")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
input("Press enter to see data visualizations.\n")

#Part 6 Create graphs
#Create histogram
plt.hist(recentAnimationData["audience_rating"], range=(0, 100), bins=20)

#Adds labels and adjusts histogram
plt.grid(True)
plt.title("Distribution of Audience Ratings for Animation Movies (After 2015)")
plt.xlabel("Audience Rating (%)")
plt.ylabel("Frequency")

#Prints interpretation of histogram
print(
  "According to the histogram, most modern animation movies released after 2015 cluster toward the upper half of audience ratings, showing generally positive audience reception."
)
print()

#Show histogram
plt.show()
input("Press enter to see the next data visualization.\n")
plt.close()

#Create scatterplot
plt.scatter(recentAnimationData["audience_rating"], recentAnimationData["critic_rating"], label="Animation Movies (After 2015)")

#Adds labels and adjusts scatterplot
plt.grid(True)
plt.title("Correlation: Critic vs. Audience Ratings (Animation After 2015)")
plt.xlabel("Audience Rating (%)")
plt.ylabel("Critic Rating (%)")
plt.xlim(0, 100)
plt.ylim(0, 100)

#Extension 1
plt.scatter(data=favMovieData, x="audience_rating", y="critic_rating", label=favMovie)
plt.legend()

print(
  "According to the scatter plot, there is a clear positive correlation between audience and critic ratings for animation movies released after 2015, meaning that highly rated movies by one group tend to be highly rated by the other. My favorite movie sits near the top-right corner, following the positive trend with both high critic and audience ratings."
)
print()


plt.show()

#Extension 3
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
print("Data for 3 favorite movies in the spreadsheet (for Dear Data visualization):\n")
threeMoviesBooleanList = movieData["movie_title"].isin(["Coco", "Inside Out", "Toy Story"])
threeMoviesData = movieData.loc[threeMoviesBooleanList]
print(threeMoviesData[["movie_title", "year_released", "genres", "critic_rating", "audience_rating"]])

print("\nThank you for reading through my data analysis!")