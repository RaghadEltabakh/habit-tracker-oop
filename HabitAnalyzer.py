from abc import ABC, abstractmethod
from datetime import timedelta, date
import json
import os

class Habit(ABC):
    def __init__(self, name):
        self.name = name
        self.records = []

    def add_record(self, record):
        """
        Add or update a record for a specific date.
        If a record with the same date exists, overwrite it.
        """

        for i in range(len(self.records)):
            if self.records[i].date == record.date:
                self.records[i] = record
                return

        self.records.append(record)


    def success_rate(self):
        """
        Calculate success rate as:
        (done days / total recorded days) * 100
        """

        if len(self.records) == 0:
            return 0
        
        done_days = 0
        for record in self.records:
            if record.is_done():
                done_days += 1

        return (done_days / len(self.records)) * 100


    @abstractmethod
    def get_streak(self):
        """
        Calculate current streak.
        Must be implemented by subclasses.
        """
        pass


class HabitRecord:
    def __init__(self, date, done):
        self.date = date
        self.done = done

    def is_done(self):
        return self.done
    


class DailyHabit(Habit):
    def get_streak(self):
        if len(self.records) == 0:
            return 0
        
        # Sort records by date
        sorted_records = sorted(self.records, key=lambda r: r.date)

        streak = 0
        last_date = None

        # Iterate backwards
        for record in reversed(sorted_records):
            if not record.is_done():
                break

            if last_date is None:
                streak = 1
            else:
                if last_date - record.date == timedelta(days=1):
                    streak += 1
                else:
                    break

            last_date = record.date

        return streak
    
    

class HabitAnalyzer:
    def __init__(self, habits):
        self.habits = habits

    def best_habit(self):
        if not self.habits:
            return None
        
        best = self.habits[0]
        for habit in self.habits[1:]:
            if habit.success_rate() > best.success_rate():
                best = habit

        return best
    
    def worst_habit(self):
        if not self.habits:
            return None
        
        worst = self.habits[0]
        for habit in self.habits[1:]:
            if habit.success_rate() < worst.success_rate():
                worst = habit

        return worst
    
    def highest_commitment_days(self):
        """
        Returns a dictionary:
        date -> number of habits done on that date
        """
        commitment = {}

        for habit in self.habits:
            for record in habit.records:
                if record.is_done():
                    if record.date not in commitment:
                        commitment[record.date] = 1
                    else:
                        commitment[record.date] += 1

        return commitment
    


    
def main():
    water = DailyHabit("Drink Water")
    exercise = DailyHabit("Exercise")
    reading = DailyHabit("Reading")
# ------------------------------------------------------

    record1 = HabitRecord(date(2026, 2, 5), True)
    record2 = HabitRecord(date(2026, 2, 4), True)
    record3 = HabitRecord(date(2026, 2, 3), True)
    record4 = HabitRecord(date(2026, 2, 2), False)
    record5 = HabitRecord(date(2026, 2, 1), True)

    water.add_record(record1)
    water.add_record(record2)
    water.add_record(record3)
    water.add_record(record4)
    water.add_record(record5)

# -------------------------------------------------------------

    record6 = HabitRecord(date(2026, 2, 5), True)
    record7 = HabitRecord(date(2026, 2, 4), True)
    record8 = HabitRecord(date(2026, 2, 3), True)
    record9 = HabitRecord(date(2026, 2, 2), False)
    record10 = HabitRecord(date(2026, 2, 1), False)

    exercise.add_record(record6)
    exercise.add_record(record7)
    exercise.add_record(record8)
    exercise.add_record(record9)
    exercise.add_record(record10)

# ------------------------------------------------------

    reading.add_record(HabitRecord(date(2026, 2, 5), True))
    reading.add_record(HabitRecord(date(2026, 2, 4), False))
    reading.add_record(HabitRecord(date(2026, 2, 3), False))
    reading.add_record(HabitRecord(date(2026, 2, 2), False))
    reading.add_record(HabitRecord(date(2026, 2, 1), True))

# ---------------------------------------------------------
# create analyzer

    analyzer = HabitAnalyzer([water, exercise, reading])

    for habit in analyzer.habits:
        print(f"Habit: {habit.name}")
        print(f"Success rate: {habit.success_rate()} %")
        print(f"Current streak: {habit.get_streak()}")
        print("-" *30)

    best = analyzer.best_habit()
    worst = analyzer.worst_habit()

    print("Best habit:", best.name if best else "None")
    print("Worst habit:", worst.name if worst else "None")

    print("Highest commitment days: ", analyzer.highest_commitment_days())

if __name__ == "__main__":
        main()



