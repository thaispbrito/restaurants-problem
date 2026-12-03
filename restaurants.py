def most_varied_visitor(visits):

    # Create a frequency map
    freq_map = {}

    for restaurant in visits:

        visitors = set(visits[restaurant])

        for visitor in visitors:

            freq_map[visitor] = freq_map.get(visitor, 0) + 1

    # Now check the winner
    max_count = 0
    winner = None

    for visitor in freq_map:

        if freq_map[visitor] > max_count:
            max_count = freq_map[visitor]
            winner = visitor

    return winner

# Time Complexity: O(n) - Process every visitor entry and then every unique visitor
# Space Complexity: O(n) - Frequency dictionary and temporary set


visits_1 = {
    "Spicy City" : ["Eliza"],
    "La Especial Norte" : ["Eliza"],
    "Sushi Kashiba": ["Xinting"],
}
assert most_varied_visitor(visits_1) == "Eliza"

visits_2 = {
    "Spicy City" : ["Auberon", "Elora"],
    "La Especial Norte": ["Elora", "Auberon", "Rowan"],
    "Sushi Kashiba": ["Xinting", "Aisha", "Xinting"],
    "Lyon's Grocery": ["Auberon", "Xinting", "Sam", "Xinting"],
    "Applebee's": ["Sam", "Eliza"],
}
assert most_varied_visitor(visits_2) == "Auberon"

visits_3 = {
    "Spicy City" : ["Elora", "Elora", "Elora"],
}
assert most_varied_visitor(visits_3) == "Elora"
print("All tests passed! If time remains, discuss time/space complexity")