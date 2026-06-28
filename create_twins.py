from adt_client import adt_client


building = {
    "$metadata": {
        "$model": "dtmi:sutd:Building;1"
    }
}

floor = {
    "$metadata": {
        "$model": "dtmi:sutd:Floor;1"
    }
}

room_template = {
    "$metadata": {
        "$model": "dtmi:sutd:Room;1"
    },
    "temperature": 25,
    "humidity": 60,
    "occupancy": 0,
    "acStatus": False,
    "lightStatus": False
}


def create_twins():
    adt_client.upsert_digital_twin("SUTD-Building", building)
    adt_client.upsert_digital_twin("Level-1", floor)

    adt_client.upsert_digital_twin("Meeting-Room", room_template)
    adt_client.upsert_digital_twin("Office-Room", room_template)
    adt_client.upsert_digital_twin("Server-Room", room_template)

    print("Twins created successfully!")

    adt_client.upsert_relationship(
        "SUTD-Building",
        "building-level1",
        {
            "$relationshipId": "building-level1",
            "$sourceId": "SUTD-Building",
            "$relationshipName": "contains",
            "$targetId": "Level-1",
        },
    )

    adt_client.upsert_relationship(
        "Level-1",
        "level1-meeting",
        {
            "$relationshipId": "level1-meeting",
            "$sourceId": "Level-1",
            "$relationshipName": "contains",
            "$targetId": "Meeting-Room",
        },
    )

    adt_client.upsert_relationship(
        "Level-1",
        "level1-office",
        {
            "$relationshipId": "level1-office",
            "$sourceId": "Level-1",
            "$relationshipName": "contains",
            "$targetId": "Office-Room",
        },
    )

    adt_client.upsert_relationship(
        "Level-1",
        "level1-server",
        {
            "$relationshipId": "level1-server",
            "$sourceId": "Level-1",
            "$relationshipName": "contains",
            "$targetId": "Server-Room",
        },
    )

    print("Relationships created successfully!")


if __name__ == "__main__":
    create_twins()