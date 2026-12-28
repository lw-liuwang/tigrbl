from tigrbl_engine_mempubsub.pubsub import PubSubHub


def test_two_subscribers_receive_one_message_each():
    hub = PubSubHub()
    first = hub.subscribe("events")
    second = hub.subscribe("events")

    assert hub.publish("events", "hello") == 2
    assert first.recv(timeout=0) == "hello"
    assert second.recv(timeout=0) == "hello"


def test_closing_one_subscriber_stops_delivery_to_it():
    hub = PubSubHub()
    first = hub.subscribe("events")
    second = hub.subscribe("events")

    first.close()
    assert hub.publish("events", "hello") == 1
    assert first.recv(timeout=0) is None
    assert second.recv(timeout=0) == "hello"
    assert hub.topics() == ["events"]


def test_closing_last_subscriber_twice_removes_topic():
    hub = PubSubHub()
    subscription = hub.subscribe("events")

    subscription.close()
    subscription.close()

    assert hub.topics() == []
    assert hub.publish("events", "hello") == 0
