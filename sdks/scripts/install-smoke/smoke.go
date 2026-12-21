package main

import (
	"fmt"

	n "github.com/B4N1-com/b4n1-enc/sdks/go"
)

func main() {
	c, err := n.New()
	if err != nil {
		panic(err)
	}
	v, err := c.Version()
	if err != nil {
		panic(err)
	}
	if v == "" {
		panic("the installed engine answered an empty version")
	}
	// The manual is embedded in the binary (§18c): a package that ships the
	// engine must also answer docs without a network.
	if _, err := c.Docs("quickstart"); err != nil {
		panic(err)
	}
	fmt.Println("ok")
}
