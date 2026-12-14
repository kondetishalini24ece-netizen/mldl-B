{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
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
      "source": [],
      "metadata": {
        "id": "IOT5ZBsJyJKt"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "!pip install numpy\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "fLt4Kun9yKVa",
        "outputId": "edcf00f6-0e64-459b-a59c-f3b16d744414"
      },
      "execution_count": 1,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Requirement already satisfied: numpy in /usr/local/lib/python3.13/dist-packages (2.4.6)\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "temperature = [25, 28, 30, 32, 35]\n",
        "\n",
        "print(temperature)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "kfWqqOlQyTXQ",
        "outputId": "3b0d6890-af48-4126-9b2b-4af388a1307f"
      },
      "execution_count": 2,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[25, 28, 30, 32, 35]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 3,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ETIra3jPyDVz",
        "outputId": "db4ff675-a570-4a4f-d387-1855a1ab524d"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[50, 56, 60, 64, 70]\n"
          ]
        }
      ],
      "source": [
        "temperature = [25, 28, 30, 32, 35]\n",
        "\n",
        "result = [x * 2 for x in temperature]\n",
        "\n",
        "print(result)\n"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "temperature = np.array([25, 28, 30, 32, 35])\n",
        "\n",
        "result = temperature * 2\n",
        "\n",
        "print(result)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "5clJ4oHMyf7z",
        "outputId": "e2b85fe0-56cd-480a-c3b6-c92678801fb9"
      },
      "execution_count": 4,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[50 56 60 64 70]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "print(\"NumPy imported successfully\")\n",
        "print(\"NumPy Version:\", np.__version__)\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "vYJgtt4Qyg6T",
        "outputId": "61b0a8fe-7251-4c99-8dd0-902d40c24807"
      },
      "execution_count": 5,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "NumPy imported successfully\n",
            "NumPy Version: 2.4.6\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "numbers = np.array([10, 20, 30, 40, 50])\n",
        "\n",
        "print(\"Array:\", numbers)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "mPzYvweqy0i3",
        "outputId": "059b3f02-bb88-4255-9065-07cfe63bedb8"
      },
      "execution_count": 7,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Array: [10 20 30 40 50]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.zeros(5)\n",
        "\n",
        "print(arr)\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "AiVs4_9SzDQL",
        "outputId": "05b74958-69b4-48ff-e161-2dbadb2c8be1"
      },
      "execution_count": 8,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[0. 0. 0. 0. 0.]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.ones(5)\n",
        "\n",
        "print(arr)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "qxB-A5RFzIdI",
        "outputId": "63cfa4ab-99f1-4de2-f277-afb64c6380ec"
      },
      "execution_count": 9,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[1. 1. 1. 1. 1.]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.arange(1, 11, 2)\n",
        "\n",
        "print(arr)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "9TpvyJW1zOpp",
        "outputId": "416a3993-b88b-4bca-8c2f-0b90284d4b31"
      },
      "execution_count": 10,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[1 3 5 7 9]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.linspace(0, 10, 5)\n",
        "\n",
        "print(arr)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "EyH-TZtnzV0B",
        "outputId": "ef5d253f-d816-4033-f3e2-4d3900c195e0"
      },
      "execution_count": 11,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[ 0.   2.5  5.   7.5 10. ]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([10, 20, 30, 40, 50])\n",
        "\n",
        "print(\"Array:\", arr)\n",
        "print(\"Number of Dimensions:\", arr.ndim)\n",
        "print(\"Shape:\", arr.shape)\n",
        "print(\"Total Elements:\", arr.size)\n",
        "print(\"Data Type:\", arr.dtype)\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "4OkOvDgqzae_",
        "outputId": "6d166ce4-92d5-4b16-a885-2c4e47767f09"
      },
      "execution_count": 12,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Array: [10 20 30 40 50]\n",
            "Number of Dimensions: 1\n",
            "Shape: (5,)\n",
            "Total Elements: 5\n",
            "Data Type: int64\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([\n",
        "    [10, 20, 30],\n",
        "    [40, 50, 60]\n",
        "])\n",
        "\n",
        "print(arr)\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "TbwoBlYkzfwg",
        "outputId": "34a2c385-1e3f-49ff-c8d5-849995448609"
      },
      "execution_count": 13,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[[10 20 30]\n",
            " [40 50 60]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(\"Dimensions:\", arr.ndim)\n",
        "print(\"Shape:\", arr.shape)\n",
        "print(\"Total Elements:\", arr.size)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "8z1JzSuuzlkI",
        "outputId": "d748825c-a0c5-43c1-b194-deaf81b41d06"
      },
      "execution_count": 14,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Dimensions: 2\n",
            "Shape: (2, 3)\n",
            "Total Elements: 6\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.zeros((2, 3))\n",
        "\n",
        "print(arr)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Q-7Y9JPozqwC",
        "outputId": "1c1499a6-c71c-4372-bea5-caa8820dbd83"
      },
      "execution_count": 15,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[[0. 0. 0.]\n",
            " [0. 0. 0.]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.ones((3, 2))\n",
        "\n",
        "print(arr)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hYVqaCufzw0v",
        "outputId": "7a833def-c290-48b7-c63a-4ba82ada63ce"
      },
      "execution_count": 16,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[[1. 1.]\n",
            " [1. 1.]\n",
            " [1. 1.]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([10, 20, 30, 40, 50])\n",
        "\n",
        "print(\"First Element:\", arr[0])\n",
        "print(\"Third Element:\", arr[2])\n",
        "print(\"Last Element:\", arr[-1])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "nr8iR1etz1Mt",
        "outputId": "5e670797-488f-4043-92d4-c8c47d461cb1"
      },
      "execution_count": 17,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "First Element: 10\n",
            "Third Element: 30\n",
            "Last Element: 50\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([\n",
        "    [10, 20, 30],\n",
        "    [40, 50, 60]\n",
        "])\n",
        "\n",
        "print(\"First Row, First Column:\", arr[0, 0])\n",
        "print(\"First Row, Third Column:\", arr[0, 2])\n",
        "print(\"Second Row, Second Column:\", arr[1, 1])\n",
        "print(\"Last Element:\", arr[-1, -1])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "j2k6EMXaz7AF",
        "outputId": "186c2126-ab9b-4cb4-8cef-af0c3778fb3c"
      },
      "execution_count": 18,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "First Row, First Column: 10\n",
            "First Row, Third Column: 30\n",
            "Second Row, Second Column: 50\n",
            "Last Element: 60\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([10, 20, 30, 40, 50, 60])\n",
        "\n",
        "print(\"First Three Elements:\", arr[0:3])\n",
        "print(\"Elements from Index 2:\", arr[2:])\n",
        "print(\"First Four Elements:\", arr[:4])\n",
        "print(\"Every Second Element:\", arr[::2])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "WdF8a30tz_vI",
        "outputId": "1a3ab5e8-9941-4b33-b0ed-e02577218351"
      },
      "execution_count": 19,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "First Three Elements: [10 20 30]\n",
            "Elements from Index 2: [30 40 50 60]\n",
            "First Four Elements: [10 20 30 40]\n",
            "Every Second Element: [10 30 50]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([\n",
        "    [10, 20, 30],\n",
        "    [40, 50, 60],\n",
        "    [70, 80, 90]\n",
        "])\n",
        "\n",
        "print(\"First Row:\")\n",
        "print(arr[0, :])\n",
        "\n",
        "print(\"Second Column:\")\n",
        "print(arr[:, 1])\n",
        "\n",
        "print(\"First Two Rows and First Two Columns:\")\n",
        "print(arr[0:2, 0:2])\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "1rCw_vTT0EzB",
        "outputId": "44df76d7-33ff-4e34-9baa-25ca8626d869"
      },
      "execution_count": 20,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "First Row:\n",
            "[10 20 30]\n",
            "Second Column:\n",
            "[20 50 80]\n",
            "First Two Rows and First Two Columns:\n",
            "[[10 20]\n",
            " [40 50]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "a = np.array([10, 20, 30])\n",
        "b = np.array([1, 2, 3])\n",
        "\n",
        "print(\"Array A:\", a)\n",
        "print(\"Array B:\", b)\n",
        "\n",
        "print(\"Addition:\", a + b)\n",
        "print(\"Subtraction:\", a - b)\n",
        "print(\"Multiplication:\", a * b)\n",
        "print(\"Division:\", a / b)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "_yTtP35N0P8b",
        "outputId": "9612e9cb-1d49-4584-ea75-8ee019adc613"
      },
      "execution_count": 22,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Array A: [10 20 30]\n",
            "Array B: [1 2 3]\n",
            "Addition: [11 22 33]\n",
            "Subtraction: [ 9 18 27]\n",
            "Multiplication: [10 40 90]\n",
            "Division: [10. 10. 10.]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([10, 20, 30, 40])\n",
        "\n",
        "print(\"Original Array:\", arr)\n",
        "\n",
        "print(\"Addition:\", arr + 5)\n",
        "print(\"Subtraction:\", arr - 5)\n",
        "print(\"Multiplication:\", arr * 2)\n",
        "print(\"Division:\", arr / 2)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "FwAbRBHE0WiA",
        "outputId": "c2de0682-cc4e-4cc4-dd48-b1f3dad6b148"
      },
      "execution_count": 23,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Original Array: [10 20 30 40]\n",
            "Addition: [15 25 35 45]\n",
            "Subtraction: [ 5 15 25 35]\n",
            "Multiplication: [20 40 60 80]\n",
            "Division: [ 5. 10. 15. 20.]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "marks = np.array([75, 80, 85, 90, 95])\n",
        "\n",
        "print(\"Marks:\", marks)\n",
        "\n",
        "print(\"Total Marks:\", np.sum(marks))\n",
        "print(\"Average Marks:\", np.mean(marks))\n",
        "print(\"Maximum Marks:\", np.max(marks))\n",
        "print(\"Minimum Marks:\", np.min(marks))\n",
        "print(\"Median Marks:\", np.median(marks))\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hfR525Od0bF4",
        "outputId": "38561790-0998-4de2-d040-c81f3968272d"
      },
      "execution_count": 24,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Marks: [75 80 85 90 95]\n",
            "Total Marks: 425\n",
            "Average Marks: 85.0\n",
            "Maximum Marks: 95\n",
            "Minimum Marks: 75\n",
            "Median Marks: 85.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([\n",
        "    [10, 20, 30],\n",
        "    [40, 50, 60]\n",
        "])\n",
        "\n",
        "print(\"Original Array:\")\n",
        "print(arr)\n",
        "\n",
        "print(\"Total Sum:\", np.sum(arr))\n",
        "\n",
        "print(\"Column-wise Sum:\")\n",
        "print(np.sum(arr, axis=0))\n",
        "\n",
        "print(\"Row-wise Sum:\")\n",
        "print(np.sum(arr, axis=1))\n",
        "\n",
        "print(\"Column-wise Average:\")\n",
        "print(np.mean(arr, axis=0))\n",
        "\n",
        "print(\"Row-wise Average:\")\n",
        "print(np.mean(arr, axis=1))\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ZMJ5l0bz0f6-",
        "outputId": "a12faa99-57fc-4e38-8752-37d9dd74323c"
      },
      "execution_count": 25,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Original Array:\n",
            "[[10 20 30]\n",
            " [40 50 60]]\n",
            "Total Sum: 210\n",
            "Column-wise Sum:\n",
            "[50 70 90]\n",
            "Row-wise Sum:\n",
            "[ 60 150]\n",
            "Column-wise Average:\n",
            "[25. 35. 45.]\n",
            "Row-wise Average:\n",
            "[20. 50.]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([10, 20, 30, 40, 50, 60])\n",
        "\n",
        "new_arr = arr.reshape(2, 3)\n",
        "\n",
        "print(\"Original Array:\")\n",
        "print(arr)\n",
        "\n",
        "print(\"Reshaped Array:\")\n",
        "print(new_arr)\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "p1I9v2bH0lFu",
        "outputId": "400be4e4-99c2-404c-e3ad-fba0c76e63a0"
      },
      "execution_count": 26,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Original Array:\n",
            "[10 20 30 40 50 60]\n",
            "Reshaped Array:\n",
            "[[10 20 30]\n",
            " [40 50 60]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "arr = np.array([1, 2, 3, 4, 5, 6])\n",
        "\n",
        "print(arr.reshape(3, 2))\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "v_ZhKawG0w5T",
        "outputId": "fb32ef6c-331d-42f6-f2e8-c31ac92fd96f"
      },
      "execution_count": 27,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "[[1 2]\n",
            " [3 4]\n",
            " [5 6]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "arr = np.array([\n",
        "    [10, 20, 30],\n",
        "    [40, 50, 60]\n",
        "])\n",
        "\n",
        "print(\"Original Array:\")\n",
        "print(arr)\n",
        "\n",
        "print(\"Transpose:\")\n",
        "print(arr.T)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "B3bfYfty00MR",
        "outputId": "523059d8-b2d5-4147-b337-56a67430263c"
      },
      "execution_count": 28,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Original Array:\n",
            "[[10 20 30]\n",
            " [40 50 60]]\n",
            "Transpose:\n",
            "[[10 40]\n",
            " [20 50]\n",
            " [30 60]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "temperature = np.array([28, 30, 32, 29, 35, 31, 33])\n",
        "\n",
        "print(\"Temperature Readings:\", temperature)\n",
        "\n",
        "average = np.mean(temperature)\n",
        "maximum = np.max(temperature)\n",
        "minimum = np.min(temperature)\n",
        "temperature_range = maximum - minimum\n",
        "\n",
        "print(\"Average Temperature:\", average)\n",
        "print(\"Maximum Temperature:\", maximum)\n",
        "print(\"Minimum Temperature:\", minimum)\n",
        "print(\"Temperature Range:\", temperature_range)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ZlrQujVA03Ms",
        "outputId": "0ca381ff-38a3-4452-b848-0646aa0c60f6"
      },
      "execution_count": 29,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Temperature Readings: [28 30 32 29 35 31 33]\n",
            "Average Temperature: 31.142857142857142\n",
            "Maximum Temperature: 35\n",
            "Minimum Temperature: 28\n",
            "Temperature Range: 7\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "sensor_data = np.array([\n",
        "    [28.5, 2.1],\n",
        "    [30.0, 2.5],\n",
        "    [32.5, 3.0],\n",
        "    [35.0, 4.2]\n",
        "])\n",
        "\n",
        "print(\"Sensor Data:\")\n",
        "print(sensor_data)\n",
        "\n",
        "print(\"Shape:\", sensor_data.shape)\n",
        "\n",
        "average_values = np.mean(sensor_data, axis=0)\n",
        "\n",
        "print(\"Average Temperature:\", average_values[0])\n",
        "print(\"Average Vibration:\", average_values[1])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "azkQqEmb08VS",
        "outputId": "183eb9f8-a2c3-4c6f-f6be-1c9c51434d4d"
      },
      "execution_count": 30,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Sensor Data:\n",
            "[[28.5  2.1]\n",
            " [30.   2.5]\n",
            " [32.5  3. ]\n",
            " [35.   4.2]]\n",
            "Shape: (4, 2)\n",
            "Average Temperature: 31.5\n",
            "Average Vibration: 2.95\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "temperature = np.array([28, 30, 32, 29, 35, 31, 33])\n",
        "\n",
        "result = temperature > 30\n",
        "\n",
        "print(\"Temperature Readings:\")\n",
        "print(temperature)\n",
        "\n",
        "print(\"Comparison Result:\")\n",
        "print(result)\n",
        "\n",
        "print(\"Readings Above 30°C:\")\n",
        "print(temperature[result])\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "XzGwuh8K1DAB",
        "outputId": "d32f3930-f5d2-415b-bffd-afba60d81ec7"
      },
      "execution_count": 31,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Temperature Readings:\n",
            "[28 30 32 29 35 31 33]\n",
            "Comparison Result:\n",
            "[False False  True False  True  True  True]\n",
            "Readings Above 30°C:\n",
            "[32 35 31 33]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import numpy as np\n",
        "\n",
        "A = np.array([\n",
        "    [1, 2],\n",
        "    [3, 4]\n",
        "])\n",
        "\n",
        "B = np.array([\n",
        "    [5, 6],\n",
        "    [7, 8]\n",
        "])\n",
        "\n",
        "result = A @ B\n",
        "\n",
        "print(\"Matrix A:\")\n",
        "print(A)\n",
        "\n",
        "print(\"Matrix B:\")\n",
        "print(B)\n",
        "\n",
        "print(\"Matrix Multiplication:\")\n",
        "print(result)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "rjXCAnmt1Iam",
        "outputId": "b02f7436-be90-4333-f39d-18eb9bba6c54"
      },
      "execution_count": 32,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Matrix A:\n",
            "[[1 2]\n",
            " [3 4]]\n",
            "Matrix B:\n",
            "[[5 6]\n",
            " [7 8]]\n",
            "Matrix Multiplication:\n",
            "[[19 22]\n",
            " [43 50]]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "_Pw0Ka4j1NLP"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}
