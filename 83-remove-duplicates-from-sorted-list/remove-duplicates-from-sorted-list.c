struct ListNode* deleteDuplicates(struct ListNode* head) {

    if (head == NULL) {
        return NULL;
    }

    struct ListNode *temp;
    struct ListNode *ptr = head;

    temp = head->next;

    while (temp != NULL) {

        if (temp->val != ptr->val) {
            ptr = temp;
            temp = temp->next;
        }
        else {
            ptr->next = temp->next;
            free(temp);
            temp = ptr->next;
        }
    }

    return head;
}