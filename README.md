# TIR (Codename)

**A Python library for creating, managing, and playing text-based animations in the terminal.**

TIR is the current codename of an open-source Python library designed to make terminal animations easier to create, organize, store, and play.

It aims to provide a simple and flexible API for working with text-based animations, including colored text, frame timing, and playback control.

## Features

Planned features for the initial release:

- Create and manage text-based animations.
- Organize animations into individual frames.
- Support multiple text segments with independent colors.
- Support named colors and RGB colors.
- Control animation speed using FPS.
- Set individual frame durations.
- Support animation looping.
- Load and save animations using the `.anim` file format.
- Play animations directly in the terminal.

## Installation

TIR is currently under development and is not yet available for installation.

## Quick Start

Usage examples and API documentation will be added as development progresses.

## Animation Format

The project uses a JSON-based animation format with the `.anim` file extension.

Each animation file is organized into two main sections:

- `head`: Contains metadata and animation settings.
- `frames`: Contains the animation frames and their content.

The format is designed to be human-readable and easy to edit.

## Project Goals

The project aims to provide a lightweight and reusable foundation for terminal-based animation workflows.

The core library is being developed independently of any graphical interface, allowing other tools and applications to build on top of it.

## Roadmap

- [x] Define core data models.
- [x] Implement animation validation.
- [x] Design the `.anim` file format.
- [ ] Implement animation loading and saving.
- [ ] Implement terminal rendering.
- [ ] Implement animation playback.
- [ ] Add command-line interface.
- [ ] Add examples and documentation.
- [ ] Publish the first stable release.

## Contributing

Contributions, ideas, and bug reports are welcome.

Please check the project's issues before starting work on major changes.

## License

This project is licensed under the [MIT License](LICENSE).
