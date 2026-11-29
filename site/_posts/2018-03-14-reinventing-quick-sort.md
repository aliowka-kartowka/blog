---
title: "Reinventing Quick Sort by improving Stupid Sort."
date: "2018-03-14 12:00:00 +0000"
permalink: "/2018/03/reinventing-quick-sort/"
categories: ["Algorithms"]
description: "Stupid sort is the sort that just randomly shuffles the array until it eventually becomes sorted. In spite of the fact that stupid sort is not so popular in production environment, it may be mentioned as an opening…"
excerpt: "Stupid sort is the sort that just randomly shuffles the array until it eventually becomes sorted. In spite of the fact that stupid sort is not so popular in production environment, it may be mentioned as an opening…"
archived: true
---

Stupid sort is the sort that just randomly shuffles the array until it eventually becomes sorted.

In spite of the fact that stupid sort is not so popular in production environment, it may be mentioned as an opening question at programming interview of any level. The discussion about optimizing this kind of search may be very interesting and useful for better understanding some sorting techniques.

In a nutshell stupid sort may be written like this:

[![]({{ '/wp-content/uploads/2018/03/Screenshot_2018-03-20-23-40-58_com.quseit.qlua5pro2.png' | relative_url }})]({{ '/wp-content/uploads/2018/03/Screenshot_2018-03-20-23-40-58_com.quseit.qlua5pro2.png' | relative_url }})

The average running time of this algorithm is terribly long. For each permutation (out of n!) we need to verify the order of all the elements in the array (n elements) which gives us O (n\*n!). On my Hexa-core Xiaomi Redmi 3 phone this process is very slow even for n=10 ending up with more than 36 million operations. In the worst case, the running time of the algorithm is unbounded, for the same reason that a tossed coin might turn up heads any number of times in a row.

The best case occurs if the list as given is already sorted; in this case the expected time complexity is O(n)

For any collection of fixed size, the expected running time of the algorithm is finite for much the same reason that the [infinite monkey theorem](https://en.m.wikipedia.org/wiki/Infinite_monkey_theorem "Infinite monkey theorem") holds: there is non-zero probability of getting  right permutation, so given an unbounded number of tries it will [almost surely](https://en.m.wikipedia.org/wiki/Almost_surely "Almost surely") eventually be chosen.

Let us demonstrate the way we can increase the average running time by adding a couple of simple rules. In our example `shuffle` each time swaps 2 random elements. What if we will not swap those pairs that already placed in a right order (left element smaller than right)? This will immediately save us a lot of swaps and also significantly decrease the running time.

Let us write down this “directional shuffle”:

```
def shuffle(arr, l, r):
    rint = random.randint
    while l &lt; r:
        m = rint(l, r)
        if arr[l] &gt; arr[m]:
            arr[m], arr[l] = arr[l], arr[m]
        l += 1
    return arr
```

Now, after adding these new rules, my phone was able to sort 100 elements in less than a second.

[![]({{ '/wp-content/uploads/2018/03/Screenshot_2018-03-13-23-49-09_com.quseit.qlua5pro2.png' | relative_url }})]({{ '/wp-content/uploads/2018/03/Screenshot_2018-03-13-23-49-09_com.quseit.qlua5pro2.png' | relative_url }})

Although the running time has decreased, it still increases very fast, when the number of elements in the array adds up. For example, to sort 1000 elements takes about 100 seconds. We increased the array size by x10 and got the x1000 slow down. This allows us to estimate our algorithm by O(n^3). It turns out that if we only could split our 1000 elements array to 10 sub-arrays by 100 elements and then sort each other separately, this would take us less than 10\*(1 sec) = 10 seconds (instead of 1000). The only thing we should figure out is how to split the array in such way that the merge back would be trivial. Apparently we can change our shuffling function a little bit so that after shuffling the value of elements in the left part of the array will be smaller than those of the elements in the right part. Shuffling written in this way may be called many times on the same part of the array until it eventually becomes sorted (stupid-sort technique). Then, after all parts of the array are sorted, the entire array becomes sorted (trivially).

Let us modify our “shuffle” to swap elements with respect to some randomly chosen element of the array (pivot):

```
def shuffle(arr, l, r):
    m = l

    # chose pivot randomly and place as last element
    p = random.randint(l, r)
    arr[p], arr[r] = arr[r], arr[p]

    # swap elements arr[l], arr[m] according to pivot arr[r]
    while l &lt; r:
        if arr[l] &lt; arr[r]:
            arr[l], arr[m] = arr[m], arr[l]
            m += 1
        l += 1

    # place pivot between 2 partitions
    arr[m], arr[r] = arr[r], arr[m]
    return m
```

The result of one run of this function is that original array was divided into 2 parts: left and right, separated by pivot. Each element on the left is smaller than pivot, and each element on the right is greater or equal than the pivot. Please notice that the function has O (n) time complexity and works in-place.

Now our stupid\_sort can be written as follows:

```
def stupid_sort(arr):
    r = len(arr) - 1
    while not is_sorted(arr):
        p = shuffle(arr, 0, r)
        p1 = shuffle(arr, 0, p)
        p2 = shuffle(arr, p, r)
        p3 = shuffle(arr, 0, p1)
        p4 = shuffle(arr, p1, p)
        p5 = shuffle(arr, p, p2)
        p6 = shuffle(arr, p2, r)
        # etc..
```

We can actually achieve the same functionality, using a recursion:

```
def stupid_sort(arr, l, r):
    if l >= r:
        return
    p = partition(arr, l, r)
    stupid_sort(arr, l, p)
    stupid_sort(arr, p + 1, r)
```

Pay attention, that is\_sorted(arr) call replaced with if l >= r: since once the size of partitions is 2 the partitions become sorted. Then the original array which consists of sorted partitions becomes also sorted.

Here is the full code resuming all the above:

```
import time
import random


def shuffle(arr, l, r):
    m = l
    p = random.randint(l, r)
    arr[p], arr[r] = arr[r], arr[p]

    while l < r:
        if arr[l] < arr[r]:
            arr[l], arr[m] = arr[m], arr[l]
            m += 1
        l += 1

    arr[m], arr[r] = arr[r], arr[m]
    return m


def stupid_sort(arr, l, r):
    if l >= r:
        return
    p = shuffle(arr, l, r)
    stupid_sort(arr, l, p)
    stupid_sort(arr, p + 1, r)


n = 100000
arr = [random.randint(1, n) for i in range(n)]
st = time.time()
stupid_sort(arr, 0, len(arr) - 1)
print time.time() - st
print arr
```

Written in such way, shuffling function has a special name – partitioning and the algorithm called Quick Sort. Its complexity is bound by number of

partitions, multiplied by complexity of shuffling each partition which is `log(n)  
* n`  
Thus, we have just demonstrated how by means of gradually improving the  
most basic and simple function, our stupid sort has been transformed into  
one of the most efficient sorting algorithms known today.
