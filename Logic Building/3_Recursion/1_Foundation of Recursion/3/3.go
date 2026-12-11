// Q3: Print only even numbers from 1 to n recursively.
// Input: An integer n
// Output: Even numbers from 1 to n

package main

import "fmt"

func printEven(n int) {
	if n == 0 {
		return
	}

	printEven(n - 1)
	if n%2 == 0 {
		fmt.Print(n, " ")
	}

}

func main() {
	var n int
	fmt.Scan(&n)
	printEven(n)
}
