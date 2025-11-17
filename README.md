>**Note**: Please **fork** this Udacity repository so you have a **remote** repository in **your** GitHub account. Then you can clone the remote repository to your local machine. Later, as a part of the project, you will push your changes to the remote repository in your GitHub account.


# US Bikeshare Data Exploration

This project analyzes bikeshare usage data from three major US cities. The Python script loads the datasets, filters them based on user input, and provides statistical insights such as the most common stations, travel times, and user demographics.

## Information about how to use your project

To use this project, you first need to fork the repository so that you have your own remote version on GitHub. Afterwards, you can clone the repository to your local machine and run the script.

A Python environment with the libraries pandas and numpy installed is required. The data is provided as CSV files and is automatically loaded based on the user’s selections. The script `bikeshare.py` is executed directly from the command line. After starting the program, the user is prompted to enter the city, the month, and the day to analyze. The script validates the inputs and will ask again if the input is invalid.

The script then displays statistics about travel times, popular stations, trip durations, and user types. Users can optionally view raw data in increments of five lines. At the end of the program, there is an option to restart the analysis.

If the CSV files are not located in the same directory or the filenames do not match the expected names, the data cannot be loaded. The expected filenames are `chicago.csv`, `new_york_city.csv`, and `washington.csv`.

### Requirements

- **python 3.x**
- Install dependencies:
  ```shell
  1     pip install pandas numpy
  ```

### Data Files

The script expects CSV files for the following cities:

```text
chicago.csv
new_york_city.csv
washington.csv
```

### How to Run

1. Clone your forked repository:
   ```
   1    git clone <your-fork-url>
   2    cd <repo-name>
   ```
2. Run the program:
   ```
   1    python bikeshare.py
   ```
3. Follow the prompts:
   - Enter a city: chicago, new york city, or washington
   - Enter a month: all, january, february, …, june
   - Enter a day: all, monday, …, sunday

### Example

```
1   Please enter the name of the city to analyze (chicago, new york city, washington):
2   chicago
3   Please enter the month to analyze (all, january, february, ..., june):
4   march
5   Please enter the day to analyze (all, monday, tuesday, ..., sunday):
6   friday
```

## Contribution guidelines

Contributions are welcome. Changes should be made in a separate branch. Pull requests should be clearly described, state the purpose of the change, and contain clean and readable code.

- Create a new branch:
```
1   git checkout -b feature-nam
```
- Commit your changes and submit a pull request

## Credits

This project is based on the Udacity course “Python Introduction” The basic structure of the script originates from the associated practice project.

## Date created

Created on November 17, 2025.