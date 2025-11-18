class TargetLoader:
    def __init__(self):
        self.targets = []

    def load_targets(self, target_file):
        with open(target_file, 'r') as file:
            self.targets = [line.strip() for line in file if line.strip()]
    
    def get_targets(self):
        return self.targets

    def add_target(self, target):
        if target not in self.targets:
            self.targets.append(target)

    def remove_target(self, target):
        if target in self.targets:
            self.targets.remove(target)