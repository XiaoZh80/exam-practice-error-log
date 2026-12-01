public class ErrorEntry {
    private final int id;
    private final String course;
    private final String topic;
    private final String note;
    private final boolean reviewed;

    public ErrorEntry(int id, String course, String topic,
                      String note, boolean reviewed) {
        this.id = id;
        this.course = course;
        this.topic = topic;
        this.note = note;
        this.reviewed = reviewed;
    }

    public int getId() {
        return id;
    }

    public String getCourse() {
        return course;
    }

    public String getTopic() {
        return topic;
    }

    public String getNote() {
        return note;
    }

    public boolean isReviewed() {
        return reviewed;
    }
}