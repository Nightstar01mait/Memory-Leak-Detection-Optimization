from locust import HttpUser, task, between

class InterviewSystemUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def simulate_interview_activity(self):
        self.client.get("/")
        self.client.get("/simulate-leak")