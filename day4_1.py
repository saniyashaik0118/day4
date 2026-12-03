{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMkyW80FaDDz/69j0EZhxMk",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/saniyashaik0118/day4/blob/main/day4_1.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "VYFPuYYPGzqy",
        "outputId": "5e690507-32c8-4de9-8a5d-8f5c62d93c6f"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter your namesaniya \n",
            "hello saniya \n"
          ]
        }
      ],
      "source": [
        "# write a function to greet a person\n",
        "name = str(input(\"enter your name\"))\n",
        "print(\"hello\" , name)"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "#create variable name,age,city and print a sentence using them\n",
        "name = str(input(\"enter your name\"))\n",
        "age = int(input(\"enter your age\"))\n",
        "city = str(input(\"enter your city\"))\n",
        "print(\"my name is\" , name)\n",
        "print(\"i am \" , age)\n",
        "print(\"i live in\" , city)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "f7wrIFZFHNkN",
        "outputId": "90a6ed51-77ea-45cb-e298-e0d117669d1c"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter your namesaniya\n",
            "enter your age18\n",
            "enter your citymadanapalle\n",
            "my name is saniya\n",
            "i am  18\n",
            "i live in madanapalle\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "#swapping the values\n",
        "a = 5\n",
        "b = 10\n",
        "a,b=b,a\n",
        "print(\"a=\" , a)\n",
        "print(\"b=\" , b)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "h8u270_JIaGV",
        "outputId": "3feb11da-e6c3-47bb-e3f4-9278f2d7acb7"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "a= 10\n",
            "b= 5\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "#convert celcius to fahrenheit\n",
        "celsius = float(input(\"enter the temperature in celcius\"))\n",
        "fahrenheit = celsius*9/5 + 32\n",
        "print(fahrenheit)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "8MQ378f9JcF-",
        "outputId": "9068229f-0c03-475b-a13b-e6211ecf3d8a"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter the temperature in celcius2\n",
            "35.6\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "#print 1 to 100 except 10\n",
        "for i in range(1, 101):\n",
        "  if i != 10:\n",
        "    print(i)\n"
      ],
      "metadata": {
        "id": "fHT0_kufK101",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "88d580c8-b293-4b89-9431-fac170a7c024"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "1\n",
            "2\n",
            "3\n",
            "4\n",
            "5\n",
            "6\n",
            "7\n",
            "8\n",
            "9\n",
            "11\n",
            "12\n",
            "13\n",
            "14\n",
            "15\n",
            "16\n",
            "17\n",
            "18\n",
            "19\n",
            "20\n",
            "21\n",
            "22\n",
            "23\n",
            "24\n",
            "25\n",
            "26\n",
            "27\n",
            "28\n",
            "29\n",
            "30\n",
            "31\n",
            "32\n",
            "33\n",
            "34\n",
            "35\n",
            "36\n",
            "37\n",
            "38\n",
            "39\n",
            "40\n",
            "41\n",
            "42\n",
            "43\n",
            "44\n",
            "45\n",
            "46\n",
            "47\n",
            "48\n",
            "49\n",
            "50\n",
            "51\n",
            "52\n",
            "53\n",
            "54\n",
            "55\n",
            "56\n",
            "57\n",
            "58\n",
            "59\n",
            "60\n",
            "61\n",
            "62\n",
            "63\n",
            "64\n",
            "65\n",
            "66\n",
            "67\n",
            "68\n",
            "69\n",
            "70\n",
            "71\n",
            "72\n",
            "73\n",
            "74\n",
            "75\n",
            "76\n",
            "77\n",
            "78\n",
            "79\n",
            "80\n",
            "81\n",
            "82\n",
            "83\n",
            "84\n",
            "85\n",
            "86\n",
            "87\n",
            "88\n",
            "89\n",
            "90\n",
            "91\n",
            "92\n",
            "93\n",
            "94\n",
            "95\n",
            "96\n",
            "97\n",
            "98\n",
            "99\n",
            "100\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "#reverse a string , ask for a word ; print it reversed\n",
        "x = \"saniya\"\n",
        "print(x[::-1])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "K9VvYMmCMc5e",
        "outputId": "cb5fe4d4-b4cf-4d35-e0c5-89f0b3abcf32"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "ayinas\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "word = str(input(\"enter a word\"))\n",
        "print(word[::-1])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "3CnclGdmNL3g",
        "outputId": "78fc15e2-9c90-4e81-ba88-b927bbc67bf4"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter a word ayinas\n",
            "saniya \n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = int(\"7\") + int(2.9)\n",
        "c = float(\"3\") * 2\n",
        "print(a, type(a))\n",
        "print(c, type(c))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "W7BxxiCvP6Mf",
        "outputId": "82bab21a-4c77-44b6-87b1-b5adf9f751fd"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "9 <class 'int'>\n",
            "6.0 <class 'float'>\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "wbKgiWhaQVZ1"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}