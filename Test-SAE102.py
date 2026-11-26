from math import *
import math
import os
from textwrap import dedent
from SAE102_El_Fardi_Breuil import *


#----------------------------TEST ------------Question 1


def test_create_answers_from_text_file():
    f = open("eleves.txt", "w")
    """
    dedent permet de supprimer les espaces d'indentation 
    communs au début de chaque ligne d'un texte multilignes,
    pour que le texte soit bien aligné à gauche.
    """

    texte = dedent("""\
    Lisa Fischer:7/4/8/5/7/10/3/7/8/5          
    Donna Weiss:4/6/2/10/2/10/4/8/7/9
    Justin Sanchez:6/5/9/2/2/7/6/7/8/4
    """)

    f.write(texte)
    f.close()
    
    assert create_answers_from_text_file("eleves.txt") == {
        "Lisa Fischer": [7, 4, 8, 5, 7, 10, 3, 7, 8, 5],
        "Donna Weiss": [4, 6, 2,10, 2, 10, 4, 8, 7, 9],
        "Justin Sanchez" : [6, 5, 9, 2, 2, 7, 6, 7, 8, 4]
    }
    os.remove("eleves.txt")

    print("Test create_answers_from_text_file : Ok")

test_create_answers_from_text_file()


#----------------------------TEST ------------Question 2

def test_Euclidean_distance(): 
    assert Euclidean_distance([7, 4, 8, 5, 7, 10, 3, 7, 8, 5], [4, 6, 2,10, 2, 10, 4, 8, 7, 9] ) == math.isclose(10.862780491200215)
    assert Euclidean_distance([1,2,3],[4,5,6]) == sqrt((1-4)**2 + (2-5)**2 + (3-6)**2) 
    assert Euclidean_distance([0,0],[0,0]) == 0 
    print("test_Euclidean_distance passed")

test_Euclidean_distance()
#---------------------------------TEST ------------Question 3 
def test_Euclidean_house():
    ref = [
    {
        "house": "Serpentard", 
        "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]
    },
    {
        "house": "Poufsouffle", 
        "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
    }, 
    {
        "house": "Serdaigle", 
        "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]
    }, 
    {
        "house": "Gryffondor", 
        "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
    } ]


    assert Euclidean_house([9, 4, 5, 3, 9, 2, 5, 1, 8, 2], ref) == "Gryffondor"
    assert Euclidean_house([4, 6, 0, 9, 1, 7, 0, 10, 0, 8], ref) == "Serpentard" 
    assert Euclidean_house([3, 2, 3, 3, 6, 5, 8, 1, 6, 9], ref) == "Poufsouffle"
    assert Euclidean_house([2, 1, 4, 2, 2, 10, 4, 3, 7, 3], ref) == "Serdaigle"
    print("test_Euclidean_house passed")


#----------------------------------Test ------------Question 4


def test_Euclidean_repartition():
    references = [   
        {"house":"Serpentard","answer":[4,6,5,9,1,7,3,10,9,8]},
        {"house":"Poufsouffle","answer":[3,4,9,3,6,5,10,1,9,9]},
        {"house":"Serdaigle","answer":[2,10,4,5,2,10,4,3,7,3]},
        {"house":"Gryffondor","answer":[9,3,6,2,10,2,5,1,8,2]}
    ]
    
    dictionnaire = {
        "Lisa Fischer":[7,4,8,5,7,10,3,7,8,5],
        "Donna Weiss":[4,6,2,10,2,10,4,8,7,9],
        "Justin Sanchez":[6,5,9,2,2,7,6,7,8,4]
    }

    assert Euclidean_repartition(dictionnaire, references) == {
        "Lisa Fischer":"Serpentard",
        "Donna Weiss":"Serpentard",
        "Justin Sanchez":"Serpentard"
    }
    
    print("Test Euclidean_repartition : Ok")

test_Euclidean_repartition()


#----------------------------------TEST ------------Question 6


def test_insertion_position_NN():
    answer = [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
    neighbors = [
        {
            "house": "Serpentard",
            "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]
        },
        {
            "house": "Poufsouffle",
            "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
        },
        {
            "house": "Serdaigle",
            "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]
        },
        {
            "house": "Gryffondor",
            "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
        }
    ]

    ref = {
        "house": "Serdaigle",
        "answer": [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
    }
    assert insertion_position_NN(answer, ref, neighbors) == 0

  
    ref = {
        "house": "Poufsouffle",
        "answer": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    }
    assert insertion_position_NN(answer, ref, neighbors) == 4

    print("test_insertion_position_NN passed")


test_insertion_position_NN()


#----------------------------------TEST ------------Question 7


def test_insertion_NN():
    neighbors = [
        {"house":"Serpentard","answer":[4,6,5,9,1,7,3,10,9,8]},
        {"house":"Poufsouffle","answer":[3,4,9,3,6,5,10,1,9,9]},
        {"house":"Serdaigle","answer":[2,10,4,5,2,10,4,3,7,3]},
        {"house":"Gryffondor","answer":[9,3,6,2,10,2,5,1,8,2]}
    ]
    
    answer = [10]*10
    ref_éloigné = {"house":"Serdaigle","answer":[1]*10}
    ref_proche = {"house":"Gryffondor","answer":[10]*10}
    
    k = 4
    n2 = neighbors.copy()
    insertion_NN(answer, ref_éloigné, n2, k)
    assert n2 == neighbors
    
    k = 5
    n3 = neighbors.copy()
    insertion_NN(answer, ref_proche, n3, k)
    assert n3[0]["house"] == "Gryffondor"

    k = 5
    n1 = neighbors.copy()
    insertion_NN(answer, ref_éloigné, n1, k)
    assert n1[-1]["house"] == "Serdaigle"
    
    print("Test insertion_NN : Ok")

test_insertion_NN()


#----------------------------------TEST ------------Question 8


def test_NN():
    answer = [2, 1, 5, 6, 8, 2, 4, 3, 5, 9]

    ref = [
        {
            "house": "Serpentard", 
            "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]
        },
        {
            "house": "Poufsouffle", 
            "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
        }, 
        {
            "house": "Serdaigle", 
            "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]
        }, 
        {
            "house": "Gryffondor", 
            "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
        } 
    ]

    assert NN(answer, ref, 2)==[
        {
            'house': 'Poufsouffle', 
            'answer': [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
        }, 
        {
            'house': 'Gryffondor', 
            'answer': [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
        }
    ]
    assert NN(answer, ref, k=3) == [
        { 'house': 'Poufsouffle', 'answer': [3, 4, 9, 3, 6, 5, 10, 1, 9, 9] },  
        { 'house': 'Gryffondor', 'answer': [9, 3, 6, 2, 10, 2, 5, 1, 8, 2] },  
        { 'house': 'Serpentard', 'answer': [4, 6, 5, 9, 1, 7, 3, 10, 9, 8] }]

#----------------------------TEST ------------Question 9 

def test_NN_house():
    neighbors1 = [
        {
            "house": "Serpentard", 
            "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]
        },
        {
            "house": "Gryffondor", 
            "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
        }, 
        {
            "house": "Serdaigle", 
            "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]
        }, 
        {
            "house": "Gryffondor", 
            "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
        }
    ]
    neighbors2 = [
        {
            "house": "Serpentard", 
            "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]
        },
        {
            "house": "Gryffondor", 
            "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]
        }, 
        {
            "house": "Serdaigle", 
            "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]
        }, 
        {
            "house": "Gryffondor", 
            "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]
        },
        {
            "house": "Serpentard", 
            "answer": [8, 6, 6, 10, 8, 5, 5, 6, 7, 8]
        }
    ]
    assert NN_house(neighbors2) == "Serpentard"
    assert NN_house(neighbors1) == "Gryffondor"


    print("test_NN_house passed")

test_NN_house()


#----------------------------TEST ------------Question 10

def test_NN_repartition():
    dictionnaire_de_reponse = {
        'Brian Bishop': [7, 5, 2, 3, 10, 10, 3, 5, 8, 10],
        'Yvonne Cohen': [4, 9, 6, 1, 9, 5, 7, 6, 4, 4],
        'Robert Carter': [1, 6, 4, 4, 2, 2, 9, 6, 10, 3], 
        'Justin Sanchez': [6, 5, 9, 2, 2, 7, 6, 7, 8, 4]
        }
    
    ensemble_de_references = [   
        {"house":"Serpentard","answer":[4,6,5,9,1,7,3,10,9,8]},
        {"house":"Poufsouffle","answer":[3,4,9,3,6,5,10,1,9,9]},
        {"house":"Serdaigle","answer":[2,10,4,5,2,10,4,3,7,3]},
        {"house":"Gryffondor","answer":[9,3,6,2,10,2,5,1,8,2]}
    ]
    assert NN_repartition(dictionnaire_de_reponse, ensemble_de_references, 1) == {
        'Ryan Griffith': 'Gryffondor', 
        'Robert Weber': 'Serdaigle',
        'Anne Hanna': 'Poufsouffle', 
        'Brian Bishop': 'Serpentard'
        }
    
    print("Test de la fonction NN_repartition: Ok")
test_NN()
