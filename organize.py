#python organize.py
#git add .
#git commit -m "Add new Codeforces solution"
#git push origin main

import os
import re
import json
import urllib.request
import shutil

# Folder where this Python file is located
REPO_PATH = os.path.dirname(os.path.abspath(__file__))


# ==========================================
# GET ALL CODEFORCES PROBLEMS
# ==========================================

print("Connecting to Codeforces...")

url = "https://codeforces.com/api/problemset.problems"

try:
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())

except Exception as e:
    print("❌ Could not connect to Codeforces.")
    print("Error:", e)
    exit()


if data["status"] != "OK":
    print("❌ Codeforces API returned an error.")
    exit()


problems = data["result"]["problems"]

# Store:
# (contest ID, problem letter) -> rating
#
# Example:
# ("2157", "A") -> 800

ratings = {}

for problem in problems:

    contest_id = problem.get("contestId")
    index = problem.get("index")
    rating = problem.get("rating")

    if contest_id is not None and index is not None:
        ratings[(str(contest_id), index)] = rating


print(f"✅ Loaded {len(ratings)} Codeforces problems.\n")


# ==========================================
# FIND ALL .CPP FILES
# ==========================================

cpp_files = []

for root, dirs, files in os.walk(REPO_PATH):

    # Don't scan folders that are already rating folders
    dirs[:] = [
        d for d in dirs
        if not (
            d.isdigit() or
            d == "2000+" or
            d == "Unrated"
        )
    ]

    for file in files:

        if file.endswith(".cpp"):
            cpp_files.append(os.path.join(root, file))


if not cpp_files:
    print("❌ No .cpp files found.")
    exit()


# ==========================================
# PROCESS EACH CPP FILE
# ==========================================

for file_path in cpp_files:

    filename = os.path.basename(file_path)

    # Expected filenames:
    #
    # 2157A.cpp
    # 2157B.cpp
    # 2171C1.cpp
    # 1234B2.cpp

    match = re.match(
        r"^(\d+)([A-Z]\d*)\.cpp$",
        filename
    )

    if not match:

        print(
            f"⚠️ Skipping {filename} "
            f"(filename format not recognized)"
        )

        continue


    contest_id = match.group(1)
    problem_index = match.group(2)


    # ======================================
    # FIND RATING
    # ======================================

    rating = ratings.get(
        (contest_id, problem_index)
    )


    if rating is None:

        folder_name = "Unrated"

        print(
            f"❓ {filename} → Rating not found"
        )

    else:

        # Problems above 2000 go into 2000+
        if rating >= 2000:
            folder_name = "2000+"
        else:
            folder_name = str(rating)

        print(
            f"✅ {filename} → {rating}"
        )


    # ======================================
    # CREATE RATING FOLDER
    # ======================================

    destination_folder = os.path.join(
        REPO_PATH,
        folder_name
    )

    os.makedirs(
        destination_folder,
        exist_ok=True
    )


    # ======================================
    # MOVE FILE
    # ======================================

    destination = os.path.join(
        destination_folder,
        filename
    )


    # Already in correct folder
    if os.path.abspath(file_path) == os.path.abspath(destination):
        continue


    # File already exists there
    if os.path.exists(destination):

        print(
            f"⚠️ {filename} already exists in "
            f"{folder_name}/"
        )

        continue


    shutil.move(
        file_path,
        destination
    )


# ==========================================
# DONE
# ==========================================

print()
print("======================================")
print("🎉 DONE!")
print("======================================")
print()
print("Your Codeforces solutions have been")
print("organized according to their ratings.")