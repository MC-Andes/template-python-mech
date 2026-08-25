from mech_project import axial_displacement


def main() -> None:
    displacement = axial_displacement(
        force=1_000.0,
        length=2.0,
        area=0.01,
        young=200e9,
    )
    print(f"Axial displacement: {displacement:.3e}")


if __name__ == "__main__":
    main()
