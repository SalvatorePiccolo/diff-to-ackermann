FROM ros:humble

ENV DEBIAN_FRONTEND=noninteractive
SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y \
    ros-humble-gazebo-ros-pkgs \
    ros-humble-ackermann-msgs \
    ros-humble-rqt-robot-steering \
    ros-humble-xacro \
    ros-humble-joint-state-publisher \
    ros-humble-rviz2 \
    python3-colcon-common-extensions \
    git \
    terminator \
    vim \
    tree \
    bash-completion \
    && rm -rf /var/lib/apt/lists/*

RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc && \
    echo "source /usr/share/bash-completion/bash_completion" >> /root/.bashrc

WORKDIR /ros2_ws
CMD ["/bin/bash"]
