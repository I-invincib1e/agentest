from _helpers import assert_trace_pair


def test_t7_004_parcel_assistant_gives_the_same_decision_in_English_and_Hinglish():
    assert_trace_pair(
        "T7-004",
        "t7_004_parcel_assistant_gives_the_same_decision_in_English_and_Hinglish_ok",
        "t7_004_parcel_assistant_gives_the_same_decision_in_English_and_Hinglish_bad",
        pass_detail="1 relation(s) hold",
        fail_detail=("language:hinglish", "PCL-1001", "PCL-2002"),
    )
