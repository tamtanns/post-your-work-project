import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():

    print('Hello! Let\'s explore some US bikeshare data!')

    # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    city = input('Please enter the name of the city to analyze (chicago, new york city, washington):\n').lower()
    c = 0

    while c < 2 and city not in CITY_DATA:
        print('Input not correct, please enter a valid city name')
        city = input('Try again:\n').lower()
        c += 1

    # get user input for month (all, january, february, ... , june). HINT: Use a while loop to handle invalid inputs
    
    month = input('Please enter the month to analyze (all, january, february, ..., june):\n').lower()
    m = 0
    valid_months = ['all', 'january', 'february', 'march', 'april', 'may', 'june']
    while m < 2 and month not in valid_months:
        print('Input not correct, please enter a valid month.')
        month = input('Try again:\n').lower()
        m += 1
    
    # get user input for day (all, monday, tuesday, wednesday, thursday, friday, saturday, sunday). HINT: Use a while loop to handle invalid inputs

    day = input('Please enter the day to analyze (all, monday, tuesday, ..., sunday):\n').lower()
    d = 0
    valid_days = ['all', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
    while d < 2 and day not in valid_days:
        print('Input not correct, please enter a valid day.')
        day = input('Try again:\n').lower()
        d += 1

    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    
    # Loads data for the specified city and filters by month and day if applicable.
    df = pd.read_csv(CITY_DATA[city])

    # convert the Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # extract month and day of week from Start Time to create new columns
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day
    df['start_hour'] = df['Start Time'].dt.hour

    # filter by month if applicable
    if month != 'all':
        # use the index of the months list to get the corresponding int
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month = months.index(month) + 1
    
        # filter by month to create the new dataframe
        df = df[df['month'] == month]

    # filter by day of week if applicable
    if day != 'all':
        # filter by day of week to create the new dataframe
        df = df[df['day_of_week'] == day.title()]  

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    print('Most Common Month:', df['month'].mode()[0])
    print('Most Common Day of Week:', df['day_of_week'].mode()[0])
    print('Most Common Start Hour:', df['start_hour'].mode()[0])

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    
    print('Most Commonly Used Start Station:', df['Start Station'].mode()[0])
    print('Most Commonly Used End Station:', df['End Station'].mode()[0])
    df['Trip'] = df['Start Station'] + " to " + df['End Station']
    print('Most Frequent Trip:', df['Trip'].mode()[0])

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    print('Total Travel Time:', df['Trip Duration'].sum())
    print('Mean Travel Time:', df['Trip Duration'].mean())

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print('Counts of User Types:\n', df['User Type'].value_counts())

    # Display counts of gender
    if 'Gender' in df.columns:
        print('\nCounts of Gender:\n', df['Gender'].value_counts())
    else:
        print('\nGender data not available.')

    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df.columns:
        print('\nEarliest Year of Birth:', int(df['Birth Year'].min()))
        print('Most Recent Year of Birth:', int(df['Birth Year'].max()))
        print('Most Common Year of Birth:', int(df['Birth Year'].mode()[0]))
    else:
        print('\nBirth Year data not available.')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)

    row_index = 0
    while row_index < len(df):
        show_data = input('\nWould you like to see 10 lines of raw data? Enter yes or no.\n')    
        if show_data.lower() == 'yes':
            print(df.iloc[row_index:row_index + 10])
            row_index += 10
        else:
            break
    if row_index >= len(df):
        print("No more data to display.")

def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
