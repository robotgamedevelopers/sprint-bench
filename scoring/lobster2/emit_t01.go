// Build inside the submitted schema repository so both declarations exercise its Lobster generator.
package main

import (
	"fmt"
	"os"

	"github.com/mas-bandwidth/schema/v3/compiler"
	"github.com/mas-bandwidth/schema/v3/internal/codegen/lobster2"
)

func emit() error {
	paths, err := compiler.GatherPaths([]string{".trial-other/unit/Pilot.schema"})
	if err != nil {
		return err
	}
	unit, err := compiler.New().Load(paths)
	if err != nil {
		return err
	}
	module, err := lobster2.T01PilotSource(unit)
	if err != nil {
		return err
	}
	_, err = os.Stdout.Write(module)
	return err
}

func main() {
	if err := emit(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
