from recommender import get_recommendations
from data_structures import add_interaction

add_interaction('u1', 'i1')
add_interaction('u1', 'i2')
add_interaction('u2', 'i2')
add_interaction('u2', 'i3')
add_interaction('u3', 'i1')
add_interaction('u3', 'i3')

print(get_recommendations('u1', 2))
